# Freedom LoRA (SDXL)

The fourth and final PPE LoRA. It adds four kinds of construction safety gear to SDXL base 1.0, each behind its own
trigger word, and leaves the rest of the prompt free:

```
a White man in his 50s with fair skin, standing, cutting a steel pipe with a chop saw, wearing an orange
zxearheadset over both ears, navy work shirt and jeans, safety glasses and work gloves, steel fabrication shop,
fluorescent light, medium shot, front view
```

| Trigger word | Gear |
|---|---|
| `zxweldinghelmet` | Welding helmet, visor lowered over the face |
| `zxrespirator` | Full-face respirator with visor and two filter cartridges |
| `zxearheadset` | Over-the-head ear muffs, cups over both ears |
| `zxsafetyharness` | Full-body harness: shoulder straps, chest strap, waist belt and two leg loops |

## Folder contents

| Path | What it is |
|---|---|
| `dataset/` | PPE-v4 training set: 160 images (40 per class, JPEG copies of the 1024 px PNGs) with their caption `.txt` files |
| `dataset/manifest.csv` | For every image: generator, seed, attempts, the full generation prompt, the training caption, and the flaw that made us replace it (if any) |
| `training/freedom_lora_config.yaml` | ai-toolkit training config (local paths replaced with relative ones) |
| `training/loss.csv` | Loss and learning rate at every step |
| `training/training_stats.txt` | Training time, GPU memory, power and parameter count |
| `training/samples/` | The 7 ai-toolkit sample prompts rendered every 250 steps (0 to 3000), and `prompts.txt` |
| `comfyui/freedom_lora_sdxl_api.json` | ComfyUI workflow (API format) used for every test image |
| `images/` | Loss graph, training progress grid, dataset overview, pipeline figure, caption example, defect types, ComfyUI graph |
| `results/images/` | The 32 test images (8 per class), one render per prompt |
| `results/test_prompts.csv` | The 32 test prompts, with the trigger-word and plain-word versions, seeds and attribute phrases |
| `evaluation/` | Per-image ratings, VQAScore, MANIQA / MUSIQ, timings, VRAM, the full results table and the scripts |

## Dataset

![Pipeline](images/pipeline.png)

The images were made from a shot list that spreads every class over people (age, skin tone, gender), poses
(standing, kneeling, crouching, sitting, bending, climbing), tasks, places, light, framing and view. Most images come
from Z-Image Turbo; 7 were made with FLUX.2 Klein 4B and a few were repaired with Qwen-Image-Edit 2511. Every image
was checked by eye. The kinds of flaw that sent an image back are shown below; `manifest.csv` names the flaw for
each image that was replaced.

![Defect types](images/dataset_defects.png)

Captions describe the person, pose, task, clothing, place, light, framing and view in plain words, with the trigger
word standing in for the gear, so the LoRA ties only the gear to the trigger word:

![Caption example](images/caption_example.jpg)

## Training

Trained with [ostris/ai-toolkit](https://github.com/ostris/ai-toolkit) on one RTX 4090 (24 GB).

| Setting | Value |
|---|---|
| Base model | SDXL base 1.0 (`stabilityai/stable-diffusion-xl-base-1.0`), bf16, not quantized |
| Network | LoRA, rank 32 / alpha 32, conv 16 / 16; text encoder not trained |
| Steps | 3000 (batch size 1), checkpoint every 250 |
| Learning rate | 1e-4, AdamW 8-bit, DDPM noise scheduler, sigmoid timesteps |
| Dataset | 160 images, buckets 512 / 768 / 1024, caption dropout 0.05 |
| Samples | 7 prompts every 250 steps, 30 steps, guidance 6 |
| Size | 92,683,028 trainable parameters (2.6% of SDXL), 177.1 MB file |
| Time | training loop 1:35:12 (1.90 s/step); peak GPU memory 12.9 GB |

![Training loss](images/training_loss.png)

![Training progress](images/training_progress.jpg)

Rows are the 7 sample prompts in `training/samples/prompts.txt`; columns are steps 0 to 3000. Step 0 is plain SDXL.

## ComfyUI

![ComfyUI graph](images/comfyui_workflow.png)

Load Checkpoint, then LoraLoader (`freedom_lora.safetensors`, model and CLIP strength 1.0), positive and negative
prompts, KSampler (DPM++ 2M Karras, 30 steps, CFG 7), VAE Decode and Save Image at 1024 x 1024. The negative prompt
is empty.

| ComfyUI folder | File |
|---|---|
| `models/checkpoints` | `sd_xl_base_1.0.safetensors` |
| `models/loras` | `freedom_lora.safetensors` |

## Results

The 32 test prompts were written for this test and none is a copy of a training caption. Each was rendered once,
with a fixed seed. The full table, with the other three models, is in
[`evaluation/results_table.md`](evaluation/results_table.md).

| Class | PPE correctness (%) |
|---|---|
| Welding helmet | 82.5 |
| Respirator | 88.6 |
| Ear muffs | 88.6 |
| Safety harness | 78.1 |
| **All** | **84.5** |

What it still gets wrong: about one image in four has a broken or doubled tool (two welding torches, a jackhammer
drawn as a bare stick), and it sometimes adds a second worker who was not asked for. Colours of the gear are not
always the ones in the prompt.

## Evaluation files

| File | What it is |
|---|---|
| `ratings.csv` | Per image and model: gear items present, PPE score, fully correct, distortion, crop, flaw, usable, five 1-5 quality scores, notes |
| `vqascore.csv`, `vqa_attributes.csv` | VQAScore (CLIP-FlanT5-XXL) for the whole prompt and for six attribute phrases |
| `iqa.csv` | MANIQA and MUSIQ per image |
| `timings.csv`, `vram.csv` | ComfyUI execution time per image and peak GPU memory per model |
| `prompt_checks.csv` | Token counts and closest training caption for every test prompt |
| `results_table.md` | Every metric for all four models |
| `scripts/` | Prompt generation, image generation through the ComfyUI API, metrics and training stats |

The ratings come from an AI rater shown each image blind (model hidden), not from a panel of people.
