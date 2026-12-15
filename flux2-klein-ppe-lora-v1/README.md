# PPE LoRA v1 (FLUX.2 Klein 4B)

The first PPE LoRA, trained on FLUX.2 Klein base 4B with dataset v1: 81 images in five classes, mostly product
shots on a white background, every caption starting with the tag `PPE1000`.

## Folder contents

| Path | What it is |
|---|---|
| `dataset/samples/` | 2 sample images per class (768 px JPEG) with their captions |
| `training/ppe_lora_flux_config.yaml` | ai-toolkit training config (local paths replaced with relative ones) |
| `training/loss.csv` | Loss and learning rate at every step |
| `comfyui/ppe_lora_flux2_klein_generation.json` | ComfyUI workflow |
| `images/` | Loss graph and a picture of the ComfyUI graph |
| `results/` | 10 ComfyUI images (a product shot and a worn shot per class) and `prompts.json` with their seeds |

| Class | Images |
|---|---|
| Welding helmet | 15 |
| Respirator | 15 |
| Ear muffs | 18 |
| Safety harness | 21 |
| Leg protection | 12 |
| **Total** | **81** |

## Training

FLUX.2 Klein base 4B (model and text encoder quantized to qfloat8), rank 32 / alpha 32 (conv 16 / 16), 3000 steps,
batch 1, lr 1e-4, AdamW 8-bit, flowmatch with weighted timesteps, caption dropout 0.05, buckets 512 / 768 / 1024,
low-VRAM mode.

![Training loss](images/training_loss.png)

## Results

Made in ComfyUI with `flux-2-klein-base-4b-fp8`, LoRA strength 0.7, euler, 20 steps, CFG 5, 1024 x 1024.

<table>
<tr><td align="center"><img src="results/01_welding_helmet_product.jpg" width="180"><br><sub>welding helmet product</sub></td><td align="center"><img src="results/03_respirator_product.jpg" width="180"><br><sub>respirator product</sub></td><td align="center"><img src="results/05_ear_muffs_product.jpg" width="180"><br><sub>ear muffs product</sub></td><td align="center"><img src="results/07_safety_harness_product.jpg" width="180"><br><sub>safety harness product</sub></td><td align="center"><img src="results/09_leg_protection_product.jpg" width="180"><br><sub>leg protection product</sub></td></tr>
<tr><td align="center"><img src="results/02_welding_helmet_worn.jpg" width="180"><br><sub>welding helmet worn</sub></td><td align="center"><img src="results/04_respirator_worn.jpg" width="180"><br><sub>respirator worn</sub></td><td align="center"><img src="results/06_ear_muffs_worn.jpg" width="180"><br><sub>ear muffs worn</sub></td><td align="center"><img src="results/08_safety_harness_worn.jpg" width="180"><br><sub>safety harness worn</sub></td><td align="center"><img src="results/10_leg_protection_worn.jpg" width="180"><br><sub>leg protection worn</sub></td></tr>
</table>

Note: this workflow feeds `ConditioningZeroOut` as the negative to the Base (not distilled) model at CFG 5. That
gives the over-saturated, halftone look in these images. An empty-text negative gives clean images, and that is what
the later comparisons use for Klein. So these results understate both Klein and this LoRA.

## ComfyUI

![ComfyUI graph](images/comfyui_workflow.png)

| ComfyUI folder | File |
|---|---|
| `models/diffusion_models` | `flux-2-klein-base-4b-fp8.safetensors` |
| `models/text_encoders` | `qwen_3_4b.safetensors` |
| `models/vae` | `flux2-vae.safetensors` |
| `models/loras` | `ppe_lora_flux.safetensors` |

## What came next

The LoRA learned the gear, but mostly as product shots, because most of dataset v1 was product shots. For the next
LoRA we wrote structured captions, added many more images of the gear being worn, and moved to SDXL, which renders
in about 5 s per image ([LoRA v2](../sdxl-ppe-lora-v2)).
