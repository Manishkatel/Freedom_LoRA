# PPE LoRA: image generation for personal protective equipment

These LoRA adapters teach text-to-image models to draw five classes of
**personal protective equipment (PPE)** accurately, both as product shots and
worn by workers on realistic job sites:

| Class | Caption wording (v1 / v2) | Trigger token (v3) |
|---|---|---|
| Welding helmet | `welding helmet` | `zxweldinghelmet` |
| Respirator (full-face) | `full-face respirator` | `zxrespirator` |
| Ear muffs (hearing protection) | `ear muff headset` / `ear muffs` | `zxearheadset` |
| Safety harness (fall protection) | `safety harness` | `zxsafetyharness` |
| Leg protection (knee and shin guards) | `leg protection` | `zxlegprotection` |

Two LoRAs are trained and documented here. A third is in development.

| LoRA | Base model | Dataset | Rank | Steps | LR | Optimizer | Config |
|---|---|---|---|---|---|---|---|
| `ppe_lora` | SDXL base 1.0 | v2 (`ppe_dataset`, 134 images) | 32 (conv 16) | 3000 | 1e-4 | adamw8bit | [ppe_lora.yaml](training_configs/ppe_lora.yaml) |
| `ppe_lora_flux` | FLUX.2 klein base 4B (qfloat8) | v1 (`ppe_images`, 81 images) | 32 (conv 16) | 3000 | 1e-4 | adamw8bit | [ppe_lora_flux.yaml](training_configs/ppe_lora_flux.yaml) |
| *LoRA 3* | n/a | v3 (`ppe_lora_final`, 195 images) | n/a | n/a | n/a | n/a | *under development* |

I trained both LoRAs with [ai-toolkit](https://github.com/ostris/ai-toolkit) on a single RTX 4090 (24 GB).
The model weights (`*.safetensors`) are **not** stored in this repository (see `.gitignore`).

## Repository layout

```
ppe_lora_github/
├── README.md
├── datasets/            # sample images + captions from each dataset version
│   ├── v1/  v2/  v3/
├── results/
│   ├── ppe_lora/        # SDXL samples (step 3000) + progression/ (steps 0-3000)
│   └── ppe_lora_flux/   # FLUX.2 klein samples generated in ComfyUI + prompts.json
├── workflows/           # ComfyUI workflow JSON for both LoRAs
├── screenshots/         # ComfyUI workflow screenshots
└── training_configs/    # ai-toolkit YAML configs
```

---

## Datasets

All dataset images are roughly 1024 px PNGs, each with a matching `.txt` caption.
This repository includes only a small sample of each dataset: 2 images per class, downscaled to 768 px JPEG.

### Dataset v1: `ppe_images` (81 images)

Short captions, mostly product shots on a white background, each starting with the `PPE1000` tag.
Used to train **ppe_lora_flux**.

| Class | Images | Sample | Caption |
|---|---|---|---|
| Welding helmet | 15 | <img src="datasets/v1/zxweldinghelmet_1.jpg" width="180"> | `PPE1000, welding helmet, front close-up of matte black shell with rectangular purple-blue tinted viewing lens, side pivot knobs, worn by person in brown work shirt holding rod in tan gloves, white background` |
|  |  | <img src="datasets/v1/zxweldinghelmet_8.jpg" width="180"> | `PPE1000, welding helmet, isolated product shot, matte black textured shell, rectangular purple tinted filter window, round side adjustment knob, front three-quarter angle, plain white background, soft studio lighting` |
| Respirator | 15 | <img src="datasets/v1/zxrespirator_1.jpg" width="180"> | `PPE1000, a full-face respirator, dark grey rubber mask with clear visor in chrome frame, twin black filter cartridges with red bands and perforated caps, black adjustable head straps, three-quarter view, white background` |
|  |  | <img src="datasets/v1/zxrespirator_8.jpg" width="180"> | `PPE1000, a full-face respirator, tight close-up of clear visor with chrome frame and rivets, dark grey nose cup inside, small dust specks, grilled center valve, red filter edges, white background, studio light` |
| Ear muffs | 18 | <img src="datasets/v1/zxearheadset_1.jpg" width="180"> | `PPE1000, ear muff headset, extreme close-up crop of glossy yellow ear cup with thick black textured cushion, chrome steel wire fork and black pivot, black headband edges, plain white background, bright studio lighting` |
|  |  | <img src="datasets/v1/zxearheadset_10.jpg" width="180"> | `PPE1000, yellow helmet-mounted ear muffs on a worker in orange hard hat, lime hi-vis vest, navy coveralls, brown boots, gloved hand raised to face, full body side view, small in frame, white background` |
| Safety harness | 21 | <img src="datasets/v1/zxsafetyharness_1.jpg" width="180"> | `PPE1000, safety harness, neon yellow-green webbing with black edging, padded grey-lined waist belt, black shoulder straps, metal square buckles and leg loops, standing three-quarter side view, isolated on white background` |
|  |  | <img src="datasets/v1/zxsafetyharness_11.jpg" width="180"> | `PPE1000, neon green safety harness on a man climbing the face of a concrete building, white hard hat, grey t-shirt, dark jeans, steep low-angle view from below, white overcast sky` |
| Leg protection | 12 | <img src="datasets/v1/zxlegprotection_1.jpg" width="180"> | `PPE1000, leg protection guard, black knee and shin guard standing upright in side view, glossy hard shell with rivets, black mesh lining, two buckle straps and velcro strap, white background, studio light` |
|  |  | <img src="datasets/v1/zxlegprotection_7.jpg" width="180"> | `PPE1000, leg protection guard, full-length front three-quarter product shot, black textured shin plate and segmented perforated knee plate, silver rivets, three black straps, mesh edges, clean white background` |
| **Total** | **81** | | |

### Dataset v2: `ppe_dataset` (134 images)

Rewritten, structured captions (item → materials and colours → fit → product or worn → view → setting → light),
with more images of the PPE worn in context. Used to train **ppe_lora** (SDXL).

| Class | Images | Sample | Caption |
|---|---|---|---|
| Welding helmet | 32 | <img src="datasets/v2/zxweldinghelmet_1.jpg" width="180"> | `welding helmet, matte black slanted shell, flush purple-tinted filter lens, side pivot knobs, lowered over the face, shell covering the chin, worn, front view, close-up, holding welding rod near the face, brown work shirt, tan welding gloves, white background, soft studio light` |
|  |  | <img src="datasets/v2/zxweldinghelmet_22.jpg" width="180"> | `welding helmet, matte black shell, purple-tinted filter lens in a raised frame, black head harness, lowered over the face, shell covering the chin, worn, in use, front three-quarter view, waist up, woman, dark ponytail, welding with a MIG torch, black leather jacket, welding gloves, sparks, fabrication workshop, welding arc glow` |
| Respirator | 31 | <img src="datasets/v2/zxrespirator_1.jpg" width="180"> | `full-face respirator, dark grey rubber face piece, clear visor in chrome rim, two red-banded black filter cartridges at the chin sides, center exhalation valve, black head harness straps with metal buckles, product only, floating, front three-quarter view, white background, soft studio light` |
|  |  | <img src="datasets/v2/zxrespirator_22.jpg" width="180"> | `full-face respirator, black visor frame, clear visor sealed around the face, blue nose cup, two olive filter cartridges at the chin sides, center exhalation valve, black head harness straps, worn, in use, front view, waist up, woman, older, light skin, curly brown hair, stirring a bucket, navy work jacket, green apron, green rubber gloves, workshop, fluorescent light` |
| Ear muffs | 25 | <img src="datasets/v2/zxearheadset_2.jpg" width="180"> | `ear muffs, over-head hearing protection, glossy yellow cups with black foam cushion rings, chrome wire forks into black pivot clips, black padded headband, product only, standing upright, front three-quarter view, white background, soft studio light` |
|  |  | <img src="datasets/v2/zxearheadset_18.jpg" width="180"> | `ear muffs, over-head hearing protection, pale grey cups with black foam cushion rings, chrome wire forks into black pivot clips, black padded headband, both cups sealed over the ears, headband across the top of the head, worn, in use, front three-quarter view, waist up, woman, middle-aged, medium-brown skin, dark hair in a bun, using an angle grinder, navy work jacket, safety glasses, work gloves, sparks, fabrication workshop, warm indoor light` |
| Safety harness | 25 | <img src="datasets/v2/zxsafetyharness_1.jpg" width="180"> | `safety harness, full-body fall protection harness, lime green webbing with black edging, grey padded waist belt, black shoulder straps, square metal adjuster buckles, leg loops, product only, standing upright, front three-quarter view, white background, soft studio light` |
|  |  | <img src="datasets/v2/zxsafetyharness_18.jpg" width="180"> | `safety harness, full-body fall protection harness, orange webbing with black edging, X crossing at the back with D-ring between the shoulder blades, black waist belt with D-rings, leg loops around both thighs, worn, in use, rear view, full body, woman, young, medium-brown skin, dark curly hair, clipping a lanyard overhead, white hard hat, hi-vis vest, navy work trousers, work gloves, steel-frame building site, overcast daylight` |
| Leg protection | 21 | <img src="datasets/v2/zxlegprotection_1.jpg" width="180"> | `leg protection, hard-shell knee and shin guard, glossy black hard shell, separate hinged kneecap plate, silver rivets, black straps with square metal adjuster buckles, mesh lining, velcro strap, product only, standing upright, side view, white background, soft studio light` |
|  |  | <img src="datasets/v2/zxlegprotection_14.jpg" width="180"> | `pair of hard-shell knee and shin guards, blue hard shells, separate hinged kneecap plates, silver rivets, black straps with metal buckles, product only, hanging on a hook, front view, white corrugated wall, fluorescent light` |
| **Total** | **134** | | |

### Dataset v3: `ppe_lora_final` (195 images)

A larger dataset of job-site scenes. Every image shows a worker wearing the PPE on a real site. Captions use
a dedicated trigger token per class (`zxweldinghelmet`, `zxrespirator`, `zxearheadset`, `zxsafetyharness`,
`zxlegprotection`) and also describe the worker, the action, clothing, setting, light and framing. This
dataset is for the third LoRA, which is still in development.

| Class | Images | Sample | Caption |
|---|---|---|---|
| Welding helmet | 38 | <img src="datasets/v3/helmet_1.jpg" width="180"> | `zxweldinghelmet, a man with medium brown skin, bending forward, MIG welding a steel plate on a bench, wearing a black zxweldinghelmet with the visor down, black work jacket and gray work pants, leather welding gloves, indoor workshop with tool pegboard, fluorescent indoor light and arc glow, three-quarter body shot, three-quarter view` |
|  |  | <img src="datasets/v3/helmet_21.jpg" width="180"> | `zxweldinghelmet, a Black man with dark skin, sitting, adjusting knobs on a welding machine, wearing a black zxweldinghelmet with the visor down, face visible through the lens, navy coveralls, white welding gloves, outdoor concrete construction site, warm daylight, medium shot, three-quarter view` |
| Respirator | 40 | <img src="datasets/v3/respirator_1.jpg" width="180"> | `zxrespirator, a White man in his 40s with light skin, bending forward, pushing a long pole across a concrete floor, wearing a zxrespirator with pink filter cartridges, sealed over the face, black jacket and gray cargo pants, white work gloves, empty concrete room, bright daylight through windows, full body shot, front view` |
|  |  | <img src="datasets/v3/respirator_21.jpg" width="180"> | `zxrespirator, a South Asian woman in her 30s with medium brown skin, on a ladder, inspecting a metal duct with a flashlight while kneeling on a stepladder, wearing a zxrespirator with pink filter cartridges, sealed over the face, white long-sleeve shirt, yellow hi-vis vest and jeans, mismatched gloves, outdoor construction site with lumber, overcast daylight, three-quarter body shot, three-quarter view` |
| Ear muffs | 39 | <img src="datasets/v3/headset_1.jpg" width="180"> | `zxearheadset, a South Asian man in his 40s with dark brown skin, standing, cutting plywood with a circular saw, wearing a red zxearheadset over both ears, black work jacket and gray pants, clear safety glasses, plain blue-gray studio, soft studio light, three-quarter body shot, front view` |
|  |  | <img src="datasets/v3/headset_20.jpg" width="180"> | `zxearheadset, a South Asian woman in her 40s with dark brown skin, standing, posing with a cordless drill resting on a stepladder, wearing an orange zxearheadset over both ears, black zip jacket, gray work gloves, indoor workshop, fluorescent indoor light, medium shot, front view` |
| Safety harness | 40 | <img src="datasets/v3/harness_1.jpg" width="180"> | `zxsafetyharness, an East Asian man in his 40s with light-medium skin, standing, leaning on a steel guardrail, wearing an orange and black zxsafetyharness with the lanyard hanging, light blue denim shirt and khaki cargo pants, white hard hat and white work gloves, elevated concrete structure, bright sunlight, three-quarter body shot, front view, printed logo on the hard hat` |
|  |  | <img src="datasets/v3/harness_21.jpg" width="180"> | `zxsafetyharness, a Latino man in his 40s with medium skin, kneeling, hammering on a flat roof, wearing an orange zxsafetyharness over the vest, navy long-sleeve shirt, orange hi-vis vest, jeans and boots, white hard hat, flat rooftop, bright daylight, three-quarter body shot, front view, printed logo on the tag` |
| Leg protection | 38 | <img src="datasets/v3/legpad_1.jpg" width="180"> | `zxlegprotection, a Middle Eastern man in his 50s with light-medium skin, crouching, lifting a cardboard box, wearing a black zxlegprotection on both legs, light blue work shirt, khaki cargo pants and black boots, plain light blue studio, soft studio light, full body shot, three-quarter view` |
|  |  | <img src="datasets/v3/legpad_21.jpg" width="180"> | `zxlegprotection, an East Asian woman in her 50s with light-medium skin, kneeling, lifting a cardboard box, wearing a black zxlegprotection on both legs, white t-shirt, jeans and black boots, white hard hat, outdoor garden/yard, soft daylight, medium shot, side view` |
| **Total** | **195** | | |

---

## LoRA 1: `ppe_lora` (SDXL)

- **Base:** `stabilityai/stable-diffusion-xl-base-1.0`
- **Dataset:** v2 (`ppe_dataset`, 134 images), buckets 512 / 768 / 1024
- **Network:** LoRA, linear rank 32 / alpha 32, conv 16 / alpha 16
- **Training:** 3000 steps, batch 1, lr 1e-4, adamw8bit, DDPM scheduler, sigmoid timesteps, bf16, caption dropout 0.05
- **Config:** [`training_configs/ppe_lora.yaml`](training_configs/ppe_lora.yaml)

### Results (step 3000, ai-toolkit samples, 30 steps, CFG 6)

<table>
<tr><td align="center"><img src="results/ppe_lora/00_ear_muffs_worn_step3000.jpg" width="180"><br><sub>ear muffs worn</sub></td><td align="center"><img src="results/ppe_lora/01_ear_muffs_helmet_mounted_product_step3000.jpg" width="180"><br><sub>ear muffs helmet mounted product</sub></td><td align="center"><img src="results/ppe_lora/02_leg_protection_worn_step3000.jpg" width="180"><br><sub>leg protection worn</sub></td><td align="center"><img src="results/ppe_lora/03_leg_protection_product_step3000.jpg" width="180"><br><sub>leg protection product</sub></td><td align="center"><img src="results/ppe_lora/04_respirator_worn_step3000.jpg" width="180"><br><sub>respirator worn</sub></td></tr>
<tr><td align="center"><img src="results/ppe_lora/05_respirator_product_step3000.jpg" width="180"><br><sub>respirator product</sub></td><td align="center"><img src="results/ppe_lora/06_safety_harness_worn_rear_step3000.jpg" width="180"><br><sub>safety harness worn rear</sub></td><td align="center"><img src="results/ppe_lora/07_safety_harness_worn_front_step3000.jpg" width="180"><br><sub>safety harness worn front</sub></td><td align="center"><img src="results/ppe_lora/08_welding_helmet_product_step3000.jpg" width="180"><br><sub>welding helmet product</sub></td><td align="center"><img src="results/ppe_lora/09_welding_helmet_worn_step3000.jpg" width="180"><br><sub>welding helmet worn</sub></td></tr>
</table>

### Training progression

<table>
<tr><th></th><th>step 0 (base)</th><th>step 1000</th><th>step 2000</th><th>step 3000</th></tr>
<tr><td>welding helmet worn</td><td><img src="results/ppe_lora/progression/welding_helmet_worn_step0000.jpg" width="160"></td><td><img src="results/ppe_lora/progression/welding_helmet_worn_step1000.jpg" width="160"></td><td><img src="results/ppe_lora/progression/welding_helmet_worn_step2000.jpg" width="160"></td><td><img src="results/ppe_lora/progression/welding_helmet_worn_step3000.jpg" width="160"></td></tr>
<tr><td>respirator worn</td><td><img src="results/ppe_lora/progression/respirator_worn_step0000.jpg" width="160"></td><td><img src="results/ppe_lora/progression/respirator_worn_step1000.jpg" width="160"></td><td><img src="results/ppe_lora/progression/respirator_worn_step2000.jpg" width="160"></td><td><img src="results/ppe_lora/progression/respirator_worn_step3000.jpg" width="160"></td></tr>
<tr><td>safety harness worn front</td><td><img src="results/ppe_lora/progression/safety_harness_worn_front_step0000.jpg" width="160"></td><td><img src="results/ppe_lora/progression/safety_harness_worn_front_step1000.jpg" width="160"></td><td><img src="results/ppe_lora/progression/safety_harness_worn_front_step2000.jpg" width="160"></td><td><img src="results/ppe_lora/progression/safety_harness_worn_front_step3000.jpg" width="160"></td></tr>
</table>

The sample prompts are in the `sample.samples` section of the training config. To generate new images in
ComfyUI, use the [SDXL workflow](#ppe_lora-sdxl-base-10-with-the-ppe-lora) below.

---

## LoRA 2: `ppe_lora_flux` (FLUX.2 klein 4B)

- **Base:** `black-forest-labs/FLUX.2-klein-base-4B`, transformer and text encoder quantized to **qfloat8**
- **Dataset:** v1 (`ppe_images`, 81 images), buckets 512 / 768 / 1024
- **Network:** LoRA, linear rank 32 / alpha 32, conv 16 / alpha 16
- **Training:** 3000 steps, batch 1, lr 1e-4, adamw8bit, flowmatch scheduler, weighted timesteps, bf16, low-VRAM mode
- **Config:** [`training_configs/ppe_lora_flux.yaml`](training_configs/ppe_lora_flux.yaml)

### Results (ComfyUI, fixed seeds)

Generated with [`workflows/ppe_lora_flux2_klein_generation.json`](workflows/ppe_lora_flux2_klein_generation.json):
`flux-2-klein-base-4b-fp8`, **LoRA strength 0.7**, Euler, 20 steps, CFG 5, 1024×1024.
The prompts follow the v1 caption style (`PPE1000, …`). In tests at strengths 0.9, 0.7 and 0.6, 0.7 drew the PPE
(especially the respirator's fit) as well as 0.9 did. The illustrated, saturated look comes from the base model
with these settings: it appears even with the LoRA turned off. Each PNG keeps the workflow metadata that ComfyUI
embeds, so dragging one into ComfyUI restores the exact graph.

<table>
<tr><td align="center"><img src="results/ppe_lora_flux/01_welding_helmet_product.png" width="180"><br><sub>welding helmet product · seed 1001</sub></td><td align="center"><img src="results/ppe_lora_flux/02_welding_helmet_worn.png" width="180"><br><sub>welding helmet worn · seed 1002</sub></td><td align="center"><img src="results/ppe_lora_flux/03_respirator_product.png" width="180"><br><sub>respirator product · seed 1003</sub></td><td align="center"><img src="results/ppe_lora_flux/04_respirator_worn.png" width="180"><br><sub>respirator worn · seed 1004</sub></td><td align="center"><img src="results/ppe_lora_flux/05_ear_muffs_product.png" width="180"><br><sub>ear muffs product · seed 1005</sub></td></tr>
<tr><td align="center"><img src="results/ppe_lora_flux/06_ear_muffs_worn.png" width="180"><br><sub>ear muffs worn · seed 1006</sub></td><td align="center"><img src="results/ppe_lora_flux/07_safety_harness_product.png" width="180"><br><sub>safety harness product · seed 1007</sub></td><td align="center"><img src="results/ppe_lora_flux/08_safety_harness_worn.png" width="180"><br><sub>safety harness worn · seed 1008</sub></td><td align="center"><img src="results/ppe_lora_flux/09_leg_protection_product.png" width="180"><br><sub>leg protection product · seed 1009</sub></td><td align="center"><img src="results/ppe_lora_flux/10_leg_protection_worn.png" width="180"><br><sub>leg protection worn · seed 1010</sub></td></tr>
</table>

<details>
<summary>Prompts and seeds</summary>

| File | Seed | Prompt |
|---|---|---|
| `01_welding_helmet_product.png` | 1001 | `PPE1000, welding helmet, matte black hood with dark filter lens window, grey ratchet headgear, front three-quarter view, centered on white background, even bright lighting` |
| `02_welding_helmet_worn.png` | 1002 | `PPE1000, welding helmet lowered over the face, black hood with dark filter lens, worker in brown coveralls welding a steel beam, leather welding gloves, sparks, side view, fabrication workshop, warm arc glow` |
| `03_respirator_product.png` | 1003 | `PPE1000, a full-face respirator, centered front view, clear wide visor with steel rim, dark grey inner nose cup, central grilled exhalation valve, two round perforated filters with red stripes, white background, soft lighting` |
| `04_respirator_worn.png` | 1004 | `PPE1000, a full-face respirator worn by a worker, clear visor sealed around the face, two round filters with red stripes at the chin, black head straps, white disposable coveralls, sanding drywall, front three-quarter view, building interior, window light` |
| `05_ear_muffs_product.png` | 1005 | `PPE1000, ear muff headset, front view looking into both black leather cushions, yellow cup shells, wide black textured headband with chrome side wires, centered on white background, even bright lighting` |
| `06_ear_muffs_worn.png` | 1006 | `PPE1000, ear muff headset worn over both ears, red cup shells, black padded headband across the top of the head, worker in grey work shirt and safety glasses using a circular saw, side view, timber-framed building interior, window light` |
| `07_safety_harness_product.png` | 1007 | `PPE1000, safety harness laid out front view, orange webbing with black borders, chest strap with metal buckle, central quick-connect clasp, grey back pad, two looped leg straps, plain white background` |
| `08_safety_harness_worn.png` | 1008 | `PPE1000, safety harness worn by a construction worker, blue webbing with black borders, chest strap, leg loops around both thighs, lanyard clipped to scaffold, white hard hat, grey t-shirt, work trousers, full body, front view, overcast daylight` |
| `09_leg_protection_product.png` | 1009 | `PPE1000, leg protection guard, upright side profile of black knee-to-shin armor, visible inner mesh padding and black backing, metal square buckles on straps, silver rivets, plain white background, even lighting` |
| `10_leg_protection_worn.png` | 1010 | `PPE1000, leg protection guards strapped over both knees and shins, glossy orange hard shells with hinged kneecap plates, worker kneeling on concrete tying rebar, navy work trousers, work boots, hi-vis vest, outdoor construction site, bright sunlight` |

</details>

---

## ComfyUI workflows

### `ppe_lora_flux`: FLUX.2 klein 4B with the PPE LoRA

[`workflows/ppe_lora_flux2_klein_generation.json`](workflows/ppe_lora_flux2_klein_generation.json)

![ppe_lora_flux ComfyUI workflow](screenshots/ppe_lora_flux_workflow.png)

Required model files (in ComfyUI's `models/` folders):

| Folder | File |
|---|---|
| `diffusion_models` | `flux-2-klein-base-4b-fp8.safetensors` |
| `text_encoders` | `qwen_3_4b.safetensors` |
| `vae` | `flux2-vae.safetensors` |
| `loras` | `ppe_lora_flux.safetensors` |

### `ppe_lora`: SDXL base 1.0 with the PPE LoRA

[`workflows/ppe_lora_sdxl_generation.json`](workflows/ppe_lora_sdxl_generation.json)

![ppe_lora SDXL ComfyUI workflow](screenshots/ppe_lora_sdxl_workflow.png)

Load Checkpoint → LoraLoader (`ppe_lora`, model and CLIP strength 1.0) → positive and negative prompts →
KSampler (dpmpp_2m karras, 30 steps, CFG 6) → VAE Decode → Save Image, 1024×1024.

Required model files (in ComfyUI's `models/` folders):

| Folder | File |
|---|---|
| `checkpoints` | `sd_xl_base_1.0.safetensors` |
| `loras` | `ppe_lora.safetensors` |

Test run of this workflow (welding helmet training prompt, seed 1010), compared with the same graph without the LoRA:

| SDXL base only | SDXL base + `ppe_lora` |
|---|---|
| <img src="results/ppe_lora/comfyui_baseline_no_lora.png" width="320"> | <img src="results/ppe_lora/comfyui_test.png" width="320"> |

---

## Training configs

- [`training_configs/ppe_lora.yaml`](training_configs/ppe_lora.yaml): SDXL
- [`training_configs/ppe_lora_flux.yaml`](training_configs/ppe_lora_flux.yaml): FLUX.2 klein 4B

These are the exact ai-toolkit configs used for training, except that the local Windows paths
(`training_folder` and the dataset `folder_path`) were replaced with generic relative paths. To retrain, point
them at your own folders, then run from the ai-toolkit folder:

```bash
python run.py path/to/ppe_lora.yaml
```

---

## Roadmap: LoRA 3 (in development)

A third LoRA is being trained on **dataset v3** (`ppe_lora_final`, 195 job-site images). It uses the trigger
tokens `zxweldinghelmet`, `zxrespirator`, `zxearheadset`, `zxsafetyharness` and `zxlegprotection`, so a
prompt can name each PPE class explicitly and combine several in scenes with multiple workers.
