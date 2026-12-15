# Model comparison: Freedom LoRA vs SDXL base, FLUX.2 Klein 4B and Qwen-Image-Edit 20B

The same 32 test prompts were given to four models on one RTX 4090. Freedom LoRA got the prompt with its trigger
words; the other three got the same prompt with the gear's plain name (`welding helmet`, `full-face respirator`,
`ear muffs`, `safety harness`). Each prompt was rendered once with a fixed seed; nothing was re-rolled.

| Folder / file | What it holds |
|---|---|
| `images/sdxl_base/` | 32 images from SDXL base 1.0 |
| `images/flux2_klein_4b/` | 32 images from FLUX.2 Klein base 4B |
| `images/qwen_image_edit/` | 32 images from Qwen-Image-Edit 2511 run as text-to-image (empty latent, no input image) |
| `grids/` | One sheet per class: the 8 prompts in rows, the four models in columns |
| `comfyui/` | The ComfyUI workflows (API format) for the three baselines |
| `test_prompts.csv` | The prompts, seeds and attribute phrases |

Freedom LoRA's own 32 images are in [`../freedom-lora-sdxl/results/images/`](../freedom-lora-sdxl/results/images).

## Settings

| Model | Settings (1024 x 1024) |
|---|---|
| SDXL base 1.0 | DPM++ 2M Karras, 30 steps, CFG 7, empty negative |
| Freedom LoRA | same as SDXL base, plus the LoRA at 1.0 / 1.0 |
| FLUX.2 Klein base 4B | official ComfyUI template: euler, Flux2Scheduler, 20 steps, CFG 5 |
| Qwen-Image-Edit 2511 (20B, fp8) | official template, Lightning LoRA off: 40 steps, CFG 4, shift 3.1, euler / simple |

Qwen-Image-Edit is an edit model, so text-to-image is not its intended use; it was the 20B model already on the PC.

## What the comparison showed

| | SDXL base | Freedom LoRA | FLUX.2 Klein 4B | Qwen-Image-Edit 20B |
|---|---|---|---|---|
| PPE correctness (%) | 27.0 | **84.5** | 55.9 | 67.4 |
| Respirator (%) | 10.9 | **88.6** | 0.0 | 10.6 |
| Usable images (%) | 18.8 | 43.8 | 43.8 | **53.1** |
| Flaw rate (%) | 15.6 | 28.1 | **12.5** | 15.6 |
| Overall visual quality (1-5) | 3.69 | 4.06 | 4.25 | **4.53** |
| Seconds per image | **5.00** | 5.02 | 11.40 | 66.52 |
| Peak VRAM (GB) | **9.1** | 9.2 | 17.5 | 22.1 |

The baselines mostly drew half masks when asked for a full-face respirator, and SDXL base sometimes drew a hard hat
instead of a welding helmet. Freedom LoRA fixed both at the same speed as plain SDXL. Klein and Qwen still make
cleaner, more realistic scenes with fewer broken tools.

![Respirator prompts, all models](grids/resp_all_models.jpg)
