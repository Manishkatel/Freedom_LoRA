"""v4 copy of metrics.py (images_v4, results_v4, validation_prompts_v4.csv, sdxl_lora4). Automatic metrics for the validation images (run inside validation\\.venv, after generation).

  results/vqascore.csv        overall VQAScore of prompt_base (same text for every model)
  results/vqa_attributes.csv  VQAScore for the six attribute phrases
  results/iqa.csv             MANIQA and MUSIQ (pyiqa, no-reference)

usage: python metrics.py [--vqa-model clip-flant5-xxl] [--skip-vqa] [--skip-iqa]
"""
import argparse
import csv
import os
import sys
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
CACHE = r".cache/t2v_metrics_hf"  # HF cache for CLIP-FlanT5 (kept out of validation/)
# t2v_metrics refuses to import without an ffmpeg binary on PATH (copied into .venv\Scripts from imageio-ffmpeg)
os.environ["PATH"] = str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"]
os.environ.setdefault("HF_HUB_OFFLINE", "0")
# XXL does not fit next to the desktop in 24 GB: stream 8 T5 encoder blocks from CPU RAM (see patch_t2v.py)
os.environ.setdefault("T2V_OFFLOAD_BLOCKS", "8")
# Windows without developer mode cannot create the HF cache symlinks: copy files instead
import huggingface_hub.file_download as _fd  # noqa: E402
_fd.are_symlinks_supported = lambda *a, **k: False
MODELS = ["sdxl_base", "sdxl_lora4", "flux2_klein_4b", "qwen_image_edit"]
ATTRS = ["attr_person", "attr_pose_action", "attr_place_light", "attr_framing", "attr_view", "attr_ppe_colour"]


def write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("wrote", path)


def run_vqa(prompts, model_name):
    import t2v_metrics
    try:
        scorer = t2v_metrics.VQAScore(model=model_name, cache_dir=CACHE)
        used = model_name
    except Exception as e:  # e.g. out of memory for xxl
        print(f"VQAScore model {model_name} failed ({e!r}); falling back to clip-flant5-xl")
        torch.cuda.empty_cache()
        scorer = t2v_metrics.VQAScore(model="clip-flant5-xl", cache_dir=CACHE)
        used = "clip-flant5-xl"
    overall, attrs = [], []
    for m in MODELS:
        for p in prompts:
            img = str(ROOT / "images_v4" / m / f"{p['id']}.png")
            texts = [p["prompt_base"]] + [p[a] for a in ATTRS]
            with torch.no_grad():
                s = scorer(images=[img], texts=texts).float().cpu().numpy()[0]
            overall.append({"model": m, "id": p["id"], "class": p["class"], "vqa_model": used,
                            "vqascore": round(float(s[0]), 5)})
            row = {"model": m, "id": p["id"], "class": p["class"], "vqa_model": used}
            row.update({a: round(float(v), 5) for a, v in zip(ATTRS, s[1:])})
            attrs.append(row)
            print(m, p["id"], f"{s[0]:.3f}", flush=True)
    write(ROOT / "results_v4" / "vqascore.csv", overall)
    write(ROOT / "results_v4" / "vqa_attributes.csv", attrs)
    del scorer
    torch.cuda.empty_cache()
    return used


def run_iqa(prompts):
    import pyiqa
    torch.manual_seed(0)
    metrics = {name: pyiqa.create_metric(name, device="cuda") for name in ("maniqa", "musiq")}
    rows = []
    for m in MODELS:
        for p in prompts:
            img = str(ROOT / "images_v4" / m / f"{p['id']}.png")
            row = {"model": m, "id": p["id"], "class": p["class"]}
            for name, fn in metrics.items():
                torch.manual_seed(0)  # MANIQA uses random crops: fix them per image
                with torch.no_grad():
                    row[name] = round(float(fn(img).item()), 5)
            rows.append(row)
            print(row, flush=True)
    write(ROOT / "results_v4" / "iqa.csv", rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vqa-model", default="clip-flant5-xxl")
    ap.add_argument("--skip-vqa", action="store_true")
    ap.add_argument("--skip-iqa", action="store_true")
    a = ap.parse_args()
    prompts = list(csv.DictReader(open(ROOT / "prompts" / "validation_prompts_v4.csv", encoding="utf-8")))
    if not a.skip_vqa:
        print("VQAScore model used:", run_vqa(prompts, a.vqa_model))
    if not a.skip_iqa:
        run_iqa(prompts)


if __name__ == "__main__":
    main()

