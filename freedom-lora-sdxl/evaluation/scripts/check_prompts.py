"""Check validation prompts: CLIP token length (<=75) and novelty vs training captions.

Writes results\\prompt_checks_v4.csv.
"""
import csv
import difflib
import sys
from pathlib import Path

from transformers import CLIPTokenizer

ROOT = Path(__file__).resolve().parents[1]
TRAIN_DIR = Path(r"datasets/ppe_v4_dataset")


def main():
    tok = CLIPTokenizer.from_pretrained("openai/clip-vit-large-patch14")
    rows = list(csv.DictReader(open(ROOT / "prompts" / "validation_prompts_v4.csv", encoding="utf-8")))
    train = {p.name: p.read_text(encoding="utf-8").strip() for p in TRAIN_DIR.glob("*.txt")}
    out, bad = [], 0
    for r in rows:
        n_lora = len(tok(r["prompt_lora"])["input_ids"]) - 2  # minus BOS/EOS
        n_base = len(tok(r["prompt_base"])["input_ids"]) - 2
        best, best_name = 0.0, ""
        for name, cap in train.items():
            s = difflib.SequenceMatcher(None, r["prompt_lora"], cap).ratio()
            if s > best:
                best, best_name = s, name
        exact = r["prompt_lora"] in train.values()
        ok = n_lora <= 75 and n_base <= 75 and not exact
        bad += not ok
        out.append({"id": r["id"], "clip_tokens_lora": n_lora, "clip_tokens_base": n_base,
                    "max_char_similarity_to_training": round(best, 3), "closest_training_caption": best_name,
                    "exact_copy": exact, "ok": ok})
        print(f"{r['id']}: lora={n_lora} base={n_base} maxsim={best:.3f} ({best_name}) {'OK' if ok else 'FAIL'}")
    with open(ROOT / "results_v4" / "prompt_checks_v4.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    print(f"{len(train)} training captions compared; failures: {bad}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

