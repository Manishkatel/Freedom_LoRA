"""v4 validation generation (ppe_lora_v4, 4 classes, 32 prompts). Same procedure as generate.py.

  * sdxl_lora4 (= sdxl_lora3 workflow, LoRA ppe_lora_v4.safetensors, strength 1.0, prompt_lora): all 32 prompts
  * sdxl_base, flux2_klein_4b, qwen_image_edit (prompt_base): only the 8 new ids (_07, _08);
    their 24 existing images are copied from images/<model>/ and their timing rows from results/timings.csv
  * per model: POST /free, baseline GPU memory, nvidia-smi peak poller, 1 warm-up (discarded),
    time = execution_success - execution_start from /history, no rerolls

Images -> images_v4/<model>/<id>.png ; results_v4/timings.csv ; results_v4/vram.csv
usage: python generate_v4.py [--models ...] [--server 127.0.0.1:8188]
"""
import argparse
import csv
import json
import shutil
import time
from pathlib import Path

import generate as g  # reuse Api, VramPoller, gpu_used_mb, set_inputs, exec_seconds, WARMUP_*

ROOT = Path(__file__).resolve().parents[1]
MODELS = ["sdxl_base", "sdxl_lora4", "flux2_klein_4b", "qwen_image_edit"]
PROMPT_COLUMN = {"sdxl_base": "prompt_base", "sdxl_lora4": "prompt_lora",
                 "flux2_klein_4b": "prompt_base", "qwen_image_edit": "prompt_base"}
NEW_SUFFIXES = ("_07", "_08")
IMG = ROOT / "images_v4"
RES = ROOT / "results_v4"


class VramPoller(g.VramPoller):
    """generate.VramPoller stores its Event as self._stop, which shadows Thread._stop and breaks join()
    on Python 3.12. Same polling (0.5 s, peak memory.used), event renamed."""

    def __init__(self, interval=0.5):
        import threading
        threading.Thread.__init__(self, daemon=True)
        self.interval, self.peak, self.samples, self._halt = interval, 0, 0, threading.Event()

    def run(self):
        while not self._halt.is_set():
            try:
                self.peak = max(self.peak, g.gpu_used_mb())
                self.samples += 1
            except Exception:
                pass
            self._halt.wait(self.interval)

    def stop(self):
        self._halt.set()
        self.join()


def workflow(model):
    if model == "sdxl_lora4":
        graph = json.loads((ROOT / "workflows" / "sdxl_lora3.json").read_text(encoding="utf-8"))
        graph["lora"]["inputs"]["lora_name"] = "ppe_lora_v4.safetensors"
        graph["lora"]["inputs"]["strength_model"] = 1.0
        graph["lora"]["inputs"]["strength_clip"] = 1.0
        p = ROOT / "workflows" / "sdxl_lora4.json"
        if not p.exists():
            p.write_text(json.dumps(graph, indent=2), encoding="utf-8")
        return graph
    return json.loads((ROOT / "workflows" / f"{model}.json").read_text(encoding="utf-8"))


def run_model(api, model, prompts):
    graph = workflow(model)
    out_dir = IMG / model
    out_dir.mkdir(parents=True, exist_ok=True)
    api.free()
    time.sleep(3)
    baseline = g.gpu_used_mb()
    poller = VramPoller()
    poller.start()
    rows = []
    try:
        pid = api.queue(g.set_inputs(graph, g.WARMUP_PROMPT, g.WARMUP_SEED, f"validation_v4/warmup_{model}"))
        warm = g.exec_seconds(api.wait(pid))
        print(f"[{model}] warm-up {warm:.2f}s (discarded)", flush=True)
        rows.append({"model": model, "id": "warmup", "seed": g.WARMUP_SEED, "seconds": round(warm, 3),
                     "warmup": 1, "source": "v4_run"})
        for p in prompts:
            dst = out_dir / f"{p['id']}.png"
            if dst.exists():
                raise RuntimeError(f"refusing to overwrite {dst}")
            pid = api.queue(g.set_inputs(graph, p[PROMPT_COLUMN[model]], p["seed"], f"validation_v4/{model}/{p['id']}"))
            h = api.wait(pid)
            secs = g.exec_seconds(h)
            imgs = [i for o in h["outputs"].values() for i in o.get("images", [])]
            if len(imgs) != 1:
                raise RuntimeError(f"expected 1 image for {p['id']}, got {len(imgs)}")
            dst.write_bytes(api.image(imgs[0]))
            rows.append({"model": model, "id": p["id"], "seed": p["seed"], "seconds": round(secs, 3),
                         "warmup": 0, "source": "v4_run"})
            print(f"[{model}] {p['id']} {secs:.2f}s", flush=True)
    finally:
        poller.stop()
    vram = {"model": model, "n_images_run": len(prompts), "baseline_used_mb": baseline, "peak_used_mb": poller.peak,
            "peak_minus_baseline_mb": poller.peak - baseline, "nvidia_smi_samples": poller.samples}
    print(f"[{model}] VRAM {vram}", flush=True)
    return rows, vram


def copy_baseline(model, old_ids):
    """Copy the 24 unchanged baseline images and their timing rows from the original validation."""
    out_dir = IMG / model
    out_dir.mkdir(parents=True, exist_ok=True)
    for i in old_ids:
        src, dst = ROOT / "images" / model / f"{i}.png", out_dir / f"{i}.png"
        if not dst.exists():
            shutil.copy2(src, dst)
    old = [r for r in csv.DictReader(open(ROOT / "results" / "timings.csv", encoding="utf-8"))
           if r["model"] == model and r["id"] in old_ids]
    assert len(old) == len(old_ids), (model, len(old))
    return [{**r, "source": "copied_from_results"} for r in old]


def write_csv(path, rows, key_order):
    rows = sorted(rows, key=key_order)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", default=MODELS, choices=MODELS)
    ap.add_argument("--server", default="127.0.0.1:8188")
    a = ap.parse_args()
    prompts = list(csv.DictReader(open(ROOT / "prompts" / "validation_prompts_v4.csv", encoding="utf-8")))
    assert len(prompts) == 32
    order = {p["id"]: n for n, p in enumerate(prompts)}
    new = [p for p in prompts if p["id"].endswith(NEW_SUFFIXES)]
    old_ids = [p["id"] for p in prompts if not p["id"].endswith(NEW_SUFFIXES)]
    RES.mkdir(exist_ok=True)
    old_vram = {r["model"]: r for r in csv.DictReader(open(ROOT / "results" / "vram.csv", encoding="utf-8"))}
    tpath, vpath = RES / "timings.csv", RES / "vram.csv"
    timings = list(csv.DictReader(open(tpath, encoding="utf-8"))) if tpath.exists() else []
    vrams = list(csv.DictReader(open(vpath, encoding="utf-8"))) if vpath.exists() else []
    api = g.Api(a.server)
    for m in a.models:
        rows, vram = run_model(api, m, prompts if m == "sdxl_lora4" else new)
        if m != "sdxl_lora4":
            rows += copy_baseline(m, old_ids)
        ref = "sdxl_lora3" if m == "sdxl_lora4" else m
        vram["old_model"] = ref
        vram["old_peak_used_mb"] = old_vram[ref]["peak_used_mb"]
        vram["old_peak_minus_baseline_mb"] = old_vram[ref]["peak_minus_baseline_mb"]
        timings = [r for r in timings if r["model"] != m] + rows
        vrams = [r for r in vrams if r["model"] != m] + [vram]
        write_csv(tpath, timings, lambda r: (MODELS.index(r["model"]), -1 if r["id"] == "warmup" else order[r["id"]]))
        write_csv(vpath, vrams, lambda r: MODELS.index(r["model"]))
    api.free()
    print("done")


if __name__ == "__main__":
    main()

