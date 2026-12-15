# PPE LoRA v3 (SDXL)

The third PPE LoRA, and the one that showed us what "prompt freedom" needs. It was trained on 200 job-site images
in five classes, each with its own trigger word: `zxweldinghelmet`, `zxrespirator`, `zxearheadset`,
`zxsafetyharness` and `zxlegprotection`.

## Folder contents

| Path | What it is |
|---|---|
| `dataset/samples/` | 2 sample images per class (768 px JPEG) with their captions |
| `training/ppe_lora_v3_config.yaml` | ai-toolkit training config (local paths replaced with relative ones) |
| `training/loss.csv` | Loss and learning rate at every step |
| `comfyui/ppe_lora_v3_sdxl_api.json` | ComfyUI workflow (API format) used for the test images |
| `images/training_loss.png` | Loss graph |
| `results/images/` | 30 test images (6 per class), one render per prompt |
| `results/test_prompts.csv` | The 30 test prompts with seeds and attribute phrases |
| `evaluation/` | Per-image ratings, VQAScore, MANIQA / MUSIQ, timings, VRAM and the results table against SDXL base, FLUX.2 Klein 4B and Qwen-Image-Edit 20B |

## Training

Same settings as Freedom LoRA: SDXL base 1.0, rank 32 / alpha 32 (conv 16 / 16), 3000 steps, batch 1, lr 1e-4,
AdamW 8-bit, DDPM with sigmoid timesteps, caption dropout 0.05, buckets 512 / 768 / 1024. The training loop took
1:31:57 (1.84 s/step).

![Training loss](images/training_loss.png)

## Results

| Metric | SDXL base | **LoRA v3** | FLUX.2 Klein 4B | Qwen-Image-Edit 20B |
|---|---|---|---|---|
| Correct PPE (%) | 10.0 | **76.7** | 36.7 | 60.0 |
| Welding helmet (%) | 16.7 | **100.0** | 50.0 | 100.0 |
| Respirator (%) | 0.0 | **100.0** | 0.0 | 33.3 |
| Ear muffs (%) | 16.7 | **83.3** | 66.7 | 83.3 |
| Safety harness (%) | 16.7 | **100.0** | 66.7 | 83.3 |
| Leg protection (%) | 0.0 | **0.0** | 0.0 | 0.0 |
| Usable images (%) | 6.7 | **53.3** | 36.7 | 46.7 |
| Flaw rate (%) | 26.7 | **40.0** | 6.7 | 16.7 |
| Seconds per image | 5.02 | **5.01** | 11.49 | 68.06 |

Full table: [`evaluation/results_table.md`](evaluation/results_table.md).

## Why there is a fourth LoRA

Leg protection scored 0 of 6. When the worker knelt, crouched or bent over, which is exactly when knee and shin
guards matter, the LoRA drew knee pads without shin guards, lost the straps, or put the guard on one leg only. The
only way to keep the class was to limit prompts to standing, actionless poses, which would take away the freedom
to prompt any pose or task. So for [Freedom LoRA](../freedom-lora-sdxl) we dropped leg protection, kept the other
four classes at 40 images each, and repaired the images with the most common flaws.
