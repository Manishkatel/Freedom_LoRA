"""Training stats for ppe_lora_v4 -> results_v4/training_v4.txt
GPU log: nvidia-smi CSV (1 s) recorded during training, 2026-11-26 22:47:58 to 2026-11-27 00:41:36.
"""
import csv
import statistics
from pathlib import Path

from safetensors import safe_open

ROOT = Path(__file__).resolve().parents[1]
GPU = Path(r"gpu_v4.csv")
LORA = Path(r"output/ppe_lora_v4/ppe_lora_v4.safetensors")


def num(s):
    return float(s.strip().split()[0])


def main():
    rows = list(csv.reader(open(GPU, encoding="utf-8")))
    hdr = [h.strip() for h in rows[0]]
    data = [dict(zip(hdr, r)) for r in rows[1:] if len(r) == len(hdr)]
    mem = [num(r["memory.used [MiB]"]) for r in data]
    util = [num(r["utilization.gpu [%]"]) for r in data]
    pw = [num(r["power.draw [W]"]) for r in data]
    busy = [i for i, u in enumerate(util) if u > 50]
    loaded = [i for i, m in enumerate(mem) if m > 5000]
    n, size = 0, LORA.stat().st_size
    with safe_open(str(LORA), "pt") as f:
        keys = list(f.keys())
        for k in keys:
            sh = f.get_slice(k).get_shape()
            c = 1
            for d in sh:
                c *= d
            n += c
    lines = [
        "ppe_lora_v4 training stats",
        "==========================",
        f"GPU log: {GPU} ({len(data)} samples, {data[0]['timestamp'].strip()} to {data[-1]['timestamp'].strip()}, ~1 s interval)",
        f"Peak memory.used: {max(mem):.0f} MiB ({max(mem)/1024:.2f} GiB) of {num(data[0]['memory.total [MiB]']):.0f} MiB",
        f"Samples with util > 50% (training): {len(busy)} ({len(busy)/len(data)*100:.1f}% of samples)",
        f"Mean GPU utilization while training (util > 50%): {statistics.mean(util[i] for i in busy):.1f} %",
        f"Mean power draw while training (util > 50%): {statistics.mean(pw[i] for i in busy):.1f} W",
        f"Mean power draw over the whole log: {statistics.mean(pw):.1f} W",
        f"Peak power draw: {max(pw):.1f} W",
        f"Mean memory.used while training (util > 50%): {statistics.mean(mem[i] for i in busy):.0f} MiB",
        "",
        "Note: during most of the run the GPU sat at 10-30 % utilization, so util > 50 % covers only a small",
        "fraction of the training time. Alternative window = samples with the model in memory (memory.used > 5000 MiB):",
        f"  {len(loaded)} samples, {data[loaded[0]]['timestamp'].strip()} to {data[loaded[-1]]['timestamp'].strip()}",
        f"  mean GPU utilization {statistics.mean(util[i] for i in loaded):.1f} %, mean power {statistics.mean(pw[i] for i in loaded):.1f} W",
        "",
        f"Final LoRA: {LORA}",
        f"File size: {size} bytes ({size/1024**2:.1f} MiB)",
        f"Tensors: {len(keys)}",
        f"Trainable parameters (sum of numel of all tensors): {n:,}",
        "",
        "Training time (from ai-toolkit log): 1:35:12 for 3000 steps "
        f"({(1*3600+35*60+12)/3000:.2f} s/step)",
        "Dataset: 160 images, 4 classes (welding helmet, respirator, ear muff headset, safety harness)",
    ]
    out = ROOT / "results_v4" / "training_v4.txt"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
