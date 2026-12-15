# PPE LoRA v2 (SDXL)

The second PPE LoRA and the first on SDXL base 1.0. It was trained on dataset v2: 134 images in five classes with
long, structured captions (item, materials and colours, fit, product or worn, view, setting, light), and with more
images of the gear being worn than dataset v1.

## Folder contents

| Path | What it is |
|---|---|
| `dataset/samples/` | 2 sample images per class (768 px JPEG) with their captions |
| `training/ppe_lora_config.yaml` | ai-toolkit training config (local paths replaced with relative ones) |
| `training/loss.csv` | Loss and learning rate at every step |
| `comfyui/ppe_lora_sdxl_generation.json` | ComfyUI workflow |
| `images/` | Loss graph and a picture of the ComfyUI graph |
| `results/step3000/` | ai-toolkit samples from the final checkpoint (30 steps, CFG 6) |
| `results/progression/` | The same 10 sample prompts at steps 0, 1000, 2000 and 3000 |
| `results/comfyui/` | A ComfyUI test of one prompt, with and without the LoRA |

| Class | Images |
|---|---|
| Welding helmet | 32 |
| Respirator | 31 |
| Ear muffs | 25 |
| Safety harness | 25 |
| Leg protection | 21 |
| **Total** | **134** |

## Training

SDXL base 1.0, rank 32 / alpha 32 (conv 16 / 16), 3000 steps, batch 1, lr 1e-4, AdamW 8-bit, DDPM with sigmoid
timesteps, caption dropout 0.05, buckets 512 / 768 / 1024, bf16.

![Training loss](images/training_loss.png)

## Results

<table>
<tr><td align="center"><img src="results/step3000/09_welding_helmet_worn_step3000.jpg" width="180"><br><sub>welding helmet worn</sub></td><td align="center"><img src="results/step3000/04_respirator_worn_step3000.jpg" width="180"><br><sub>respirator worn</sub></td><td align="center"><img src="results/step3000/00_ear_muffs_worn_step3000.jpg" width="180"><br><sub>ear muffs worn</sub></td><td align="center"><img src="results/step3000/07_safety_harness_worn_front_step3000.jpg" width="180"><br><sub>safety harness worn</sub></td><td align="center"><img src="results/step3000/02_leg_protection_worn_step3000.jpg" width="180"><br><sub>leg protection worn</sub></td></tr>
<tr><td align="center"><img src="results/step3000/08_welding_helmet_product_step3000.jpg" width="180"><br><sub>welding helmet product</sub></td><td align="center"><img src="results/step3000/05_respirator_product_step3000.jpg" width="180"><br><sub>respirator product</sub></td><td align="center"><img src="results/step3000/01_ear_muffs_helmet_mounted_product_step3000.jpg" width="180"><br><sub>ear muffs product</sub></td><td align="center"><img src="results/step3000/06_safety_harness_worn_rear_step3000.jpg" width="180"><br><sub>safety harness rear</sub></td><td align="center"><img src="results/step3000/03_leg_protection_product_step3000.jpg" width="180"><br><sub>leg protection product</sub></td></tr>
</table>

### Training progression

<table>
<tr><th></th><th>step 0 (base)</th><th>step 1000</th><th>step 2000</th><th>step 3000</th></tr>
<tr><td>welding helmet worn</td><td><img src="results/progression/welding_helmet_worn_step0000.jpg" width="160"></td><td><img src="results/progression/welding_helmet_worn_step1000.jpg" width="160"></td><td><img src="results/progression/welding_helmet_worn_step2000.jpg" width="160"></td><td><img src="results/progression/welding_helmet_worn_step3000.jpg" width="160"></td></tr>
<tr><td>respirator worn</td><td><img src="results/progression/respirator_worn_step0000.jpg" width="160"></td><td><img src="results/progression/respirator_worn_step1000.jpg" width="160"></td><td><img src="results/progression/respirator_worn_step2000.jpg" width="160"></td><td><img src="results/progression/respirator_worn_step3000.jpg" width="160"></td></tr>
<tr><td>safety harness worn</td><td><img src="results/progression/safety_harness_worn_front_step0000.jpg" width="160"></td><td><img src="results/progression/safety_harness_worn_front_step1000.jpg" width="160"></td><td><img src="results/progression/safety_harness_worn_front_step2000.jpg" width="160"></td><td><img src="results/progression/safety_harness_worn_front_step3000.jpg" width="160"></td></tr>
</table>

## ComfyUI

![ComfyUI graph](images/comfyui_workflow.png)

Load Checkpoint, LoraLoader (model and CLIP strength 1.0), KSampler (DPM++ 2M Karras, 30 steps, CFG 6), VAE Decode,
Save Image at 1024 x 1024. Test of one prompt (seed 1010) without and with the LoRA:

| SDXL base only | SDXL base + LoRA v2 |
|---|---|
| <img src="results/comfyui/comfyui_baseline_no_lora.jpg" width="300"> | <img src="results/comfyui/comfyui_test.jpg" width="300"> |

## What came next

SDXL learned the gear well and runs at about 5 s per image, so SDXL stayed the base model. The images still leaned
towards product shots and standing poses, so [LoRA v3](../sdxl-ppe-lora-v3) moved to 200 job-site images with a
trigger word per class.
