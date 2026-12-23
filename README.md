# Freedom LoRA

An SDXL LoRA that teaches Stable Diffusion XL to draw four kinds of construction safety gear the right way:
welding helmets, full-face respirators, ear muffs and full-body safety harnesses. You write a normal prompt with
one trigger word for the gear, and you stay free to choose the worker, the pose, the task, the place, the light
and the camera. We call that **prompt freedom**, and it is where the name comes from.

Public PPE datasets mostly show hard hats and safety vests. Harnesses, respirators, ear muffs and welding helmets
hardly appear, so detectors for them have little to learn from. Freedom LoRA is meant to make that missing
training data. It is the fourth PPE LoRA we trained; the three earlier ones are kept here too, with what each
one taught us.

## Generated images

All images below come from Freedom LoRA in ComfyUI, one image per prompt, fixed seed, no re-rolls. Click a picture
to see the full-size image. The prompts are in [`test_prompts.csv`](freedom-lora-sdxl/results/test_prompts.csv).

<table>
<tr>
<td width="25%"><a href="freedom-lora-sdxl/results/images/val_weld_04.jpg"><img src="previews/freedom_weld_04.jpg" width="200"></a></td>
<td width="25%"><a href="freedom-lora-sdxl/results/images/val_resp_02.jpg"><img src="previews/freedom_resp_02.jpg" width="200"></a></td>
<td width="25%"><a href="freedom-lora-sdxl/results/images/val_ear_07.jpg"><img src="previews/freedom_ear_07.jpg" width="200"></a></td>
<td width="25%"><a href="freedom-lora-sdxl/results/images/val_harn_01.jpg"><img src="previews/freedom_harn_01.jpg" width="200"></a></td>
</tr>
<tr>
<td width="25%" align="center"><sub><b>Welding helmet</b>, sitting on a steel beam, welding a connection</sub></td>
<td width="25%" align="center"><sub><b>Respirator</b>, kneeling, spray painting a door frame</sub></td>
<td width="25%" align="center"><sub><b>Ear muffs</b>, cutting steel pipe with a chop saw</sub></td>
<td width="25%" align="center"><sub><b>Safety harness</b>, on a beam, lanyard clipped to an anchor</sub></td>
</tr>
<tr>
<td width="25%"><a href="freedom-lora-sdxl/results/images/val_weld_08.jpg"><img src="previews/freedom_weld_08.jpg" width="200"></a></td>
<td width="25%"><a href="freedom-lora-sdxl/results/images/val_resp_05.jpg"><img src="previews/freedom_resp_05.jpg" width="200"></a></td>
<td width="25%"><a href="freedom-lora-sdxl/results/images/val_ear_05.jpg"><img src="previews/freedom_ear_05.jpg" width="200"></a></td>
<td width="25%"><a href="freedom-lora-sdxl/results/images/val_harn_03.jpg"><img src="previews/freedom_harn_03.jpg" width="200"></a></td>
</tr>
<tr>
<td width="25%" align="center"><sub><b>Welding helmet</b>, welding a column splice</sub></td>
<td width="25%" align="center"><sub><b>Respirator</b>, bending forward, shoveling debris</sub></td>
<td width="25%" align="center"><sub><b>Ear muffs</b>, driving a compact excavator</sub></td>
<td width="25%" align="center"><sub><b>Safety harness</b>, rear view, guiding a crane load</sub></td>
</tr>
</table>

## Same prompt, four models

Each row is one prompt given to SDXL base, Freedom LoRA, FLUX.2 Klein 4B and Qwen-Image-Edit 2511 (20B). The
baselines get the same prompt with plain words in place of the trigger word. All 32 test prompts for every model
are in [`comparison/`](comparison).

<table>
<tr>
<th width="25%">SDXL base</th><th width="25%">Freedom LoRA</th><th width="25%">FLUX.2 Klein 4B</th><th width="25%">Qwen-Image-Edit 20B</th>
</tr>
<tr>
<td><img src="previews/compare_weld_08_sdxl.jpg" width="200"></td>
<td><img src="previews/compare_weld_08_freedom.jpg" width="200"></td>
<td><img src="previews/compare_weld_08_klein.jpg" width="200"></td>
<td><img src="previews/compare_weld_08_qwen.jpg" width="200"></td>
</tr>
<tr><td colspan="4" align="center"><sub>Welding a steel column splice, green welding helmet with the visor down</sub></td></tr>
<tr>
<td><img src="previews/compare_resp_02_sdxl.jpg" width="200"></td>
<td><img src="previews/compare_resp_02_freedom.jpg" width="200"></td>
<td><img src="previews/compare_resp_02_klein.jpg" width="200"></td>
<td><img src="previews/compare_resp_02_qwen.jpg" width="200"></td>
</tr>
<tr><td colspan="4" align="center"><sub>Kneeling, spray painting a door frame, gray full-face respirator with magenta cartridges</sub></td></tr>
<tr>
<td><img src="previews/compare_ear_07_sdxl.jpg" width="200"></td>
<td><img src="previews/compare_ear_07_freedom.jpg" width="200"></td>
<td><img src="previews/compare_ear_07_klein.jpg" width="200"></td>
<td><img src="previews/compare_ear_07_qwen.jpg" width="200"></td>
</tr>
<tr><td colspan="4" align="center"><sub>Cutting steel pipe with a chop saw, orange ear muffs over both ears</sub></td></tr>
<tr>
<td><img src="previews/compare_harn_01_sdxl.jpg" width="200"></td>
<td><img src="previews/compare_harn_01_freedom.jpg" width="200"></td>
<td><img src="previews/compare_harn_01_klein.jpg" width="200"></td>
<td><img src="previews/compare_harn_01_qwen.jpg" width="200"></td>
</tr>
<tr><td colspan="4" align="center"><sub>Installing a deck panel on a steel beam, yellow safety harness, lanyard clipped to an anchor</sub></td></tr>
</table>

## The four LoRAs

| Folder | LoRA | Base model | Dataset | What we learned |
|---|---|---|---|---|
| [`flux2-klein-ppe-lora-v1/`](flux2-klein-ppe-lora-v1) | LoRA 1 | FLUX.2 Klein base 4B | v1: 81 images, mostly product shots | The gear was learned, but mostly as product shots on white backgrounds |
| [`sdxl-ppe-lora-v2/`](sdxl-ppe-lora-v2) | LoRA 2 | SDXL base 1.0 | v2: 134 images, structured captions | SDXL learns the gear well and runs at 5 s per image; more worn-in-context images needed |
| [`sdxl-ppe-lora-v3/`](sdxl-ppe-lora-v3) | LoRA 3 | SDXL base 1.0 | v3: 200 job-site images, 5 classes with trigger words | Best at the right PPE (76.7%), but leg protection failed in kneeling and bending poses |
| [`freedom-lora-sdxl/`](freedom-lora-sdxl) | **LoRA 4: Freedom LoRA** | SDXL base 1.0 | PPE-v4: 160 images, 4 classes, reviewed and repaired | Leg protection dropped to keep full pose and action freedom; 84.5% PPE correctness |

On the third LoRA, leg protection straps kept going wrong whenever the worker knelt or bent over: the straps
were missing or only one leg had them. Keeping leg protection would have meant limiting users to standing,
actionless prompts. We chose to drop the class and keep prompt freedom for the other four.

## Dataset coverage

A reviewer described each of the 159 rendered PPE-v4 images in a 16-field record of what the image actually shows,
then gave a verdict: 103 keep, 54 fix and 2 reject. Flawed and missing images were replaced, giving the 160 training
images. Counted from the review records (Figure 2 of the paper):

| Attribute | Coverage |
|---|---|
| Poses | 7 |
| Work actions | 133 distinct |
| Clothing | 92 distinct outfits |
| PPE colour and state | 69 distinct descriptions |
| Backgrounds | 68 distinct |
| Lighting | 34 distinct set-ups |
| Skin tone | 6 groups |
| Gender | 114 men, 42 women, 3 unclear |
| Framing | few full-body (11) and close-up (7) shots |

The gender and framing gaps come from the generator. The most common flaws found in review were logos on the gear
(17), actions that make no sense (15), a face visible through a dark welding lens (8), no torch at the arc (7),
harness straps in a V at the crotch (7) and a half mask instead of a full-face mask (4).

## What is in this repository

```
Freedom_LoRA/
├── README.md
├── previews/                          # small images used in this README
├── presentations_documents/           # slide decks (named by date), paper figures, the ASCE conference paper and the travel grant application
├── freedom-lora-sdxl/                 # LoRA 4: Freedom LoRA (the main one)
│   ├── README.md                      # dataset, training, ComfyUI and results in detail
│   ├── dataset/                       # PPE-v4: 160 images + captions
│   │   ├── helmet/  respirator/  headset/  harness/   # 40 images + 40 .txt captions each
│   │   └── manifest.csv               # generator, seed, full prompt and caption for every image
│   ├── training/
│   │   ├── freedom_lora_config.yaml   # ai-toolkit config
│   │   ├── loss.csv                   # loss and learning rate at every step
│   │   ├── training_stats.txt         # time, GPU memory, parameter count
│   │   └── samples/                   # 7 sample prompts every 250 steps (0-3000) + prompts.txt
│   ├── comfyui/                       # freedom_lora_sdxl_api.json
│   ├── images/                        # loss graph, progress grid, dataset overview, pipeline, workflow
│   ├── results/
│   │   ├── images/                    # 32 test images (8 per class)
│   │   └── test_prompts.csv           # the 32 test prompts and seeds
│   └── evaluation/                    # ratings, VQAScore, MANIQA/MUSIQ, timings, VRAM,
│       └── scripts/                   #   results table and the Python scripts
├── comparison/                        # same 32 prompts on SDXL base, FLUX.2 Klein 4B, Qwen-Image-Edit 20B
│   ├── README.md
│   ├── images/                        # sdxl_base/  flux2_klein_4b/  qwen_image_edit/ (32 each)
│   ├── grids/                         # one sheet per class: prompts x models
│   ├── comfyui/                       # baseline workflows
│   └── test_prompts.csv
├── sdxl-ppe-lora-v3/                  # LoRA 3: 5 classes incl. leg protection
│   ├── README.md
│   ├── dataset/samples/               # 2 images + captions per class
│   ├── training/                      # config + loss.csv
│   ├── comfyui/                       # ComfyUI workflow
│   ├── images/                        # loss graph
│   ├── results/                       # 30 test images + prompts
│   └── evaluation/                    # ratings, metrics and results table
├── sdxl-ppe-lora-v2/                  # LoRA 2: first SDXL LoRA
│   ├── README.md
│   ├── dataset/samples/               # 2 images + captions per class
│   ├── training/                      # config + loss.csv
│   ├── comfyui/                       # ComfyUI workflow
│   ├── images/                        # loss graph, workflow picture
│   └── results/                       # step3000/  progression/  comfyui/
└── flux2-klein-ppe-lora-v1/           # LoRA 1: FLUX.2 Klein 4B
    ├── README.md
    ├── dataset/samples/               # 2 images + captions per class
    ├── training/                      # config + loss.csv
    ├── comfyui/                       # ComfyUI workflow
    ├── images/                        # loss graph, workflow picture
    └── results/                       # 10 ComfyUI images + prompts.json
```

## Presentations and documents

| File | What it is |
|---|---|
| [`2026-09-29_Construction_PPE_Datasets.pptx`](presentations_documents/2026-09-29_Construction_PPE_Datasets.pptx) | Review of public construction PPE datasets |
| [`2026-10-06_PPE_Ecommerce_Platforms_Report.pptx`](presentations_documents/2026-10-06_PPE_Ecommerce_Platforms_Report.pptx) | PPE e-commerce platforms report |
| [`2026-10-27_PPE_LoRA_Dataset_Presentation.pptx`](presentations_documents/2026-10-27_PPE_LoRA_Dataset_Presentation.pptx) | PPE LoRA dataset |
| [`2026-11-03_Construction_PPE_LoRA_Training_and_Dataset_Preparation.pptx`](presentations_documents/2026-11-03_Construction_PPE_LoRA_Training_and_Dataset_Preparation.pptx) | Training and dataset preparation |
| [`2026-11-03_PPE_LoRA_Training_Options_and_Final_Solution.pptx`](presentations_documents/2026-11-03_PPE_LoRA_Training_Options_and_Final_Solution.pptx) | Training options and the chosen solution |
| [`2026-11-03_PPE_LoRA_Training_Problems_and_Solutions.pptx`](presentations_documents/2026-11-03_PPE_LoRA_Training_Problems_and_Solutions.pptx) | Training problems and solutions |
| [`2026-11-17_LoRA_Training_Results.pptx`](presentations_documents/2026-11-17_LoRA_Training_Results.pptx), [`_v2`](presentations_documents/2026-11-17_LoRA_Training_Results_v2.pptx) | LoRA training results |
| [`Freedom_LoRA_Figures_v4.pptx`](presentations_documents/Freedom_LoRA_Figures_v4.pptx) | The six figures of the 10-page paper draft as editable slides; Figure 2 is one column chart of the data coverage |
| [`Concept_Figures_Freedom_LoRA.pptx`](presentations_documents/Concept_Figures_Freedom_LoRA.pptx) | Concept figures for the paper (6 slides): methodology, dataset coverage, kept and rejected images, dataset construction and training, all 32 test images, comparison with the three other models |
| [`ASCE_Conference_Paper.docx`](presentations_documents/ASCE_Conference_Paper.docx), [`.pdf`](presentations_documents/ASCE_Conference_Paper.pdf) | ASCE conference paper (16-page version of 17 December 2026) |
| [`JSI_Travel_Grant_Application_Katel_ASC2027.docx`](presentations_documents/JSI_Travel_Grant_Application_Katel_ASC2027.docx) | JSI travel grant application |
| [`eval_prompts.csv`](presentations_documents/eval_prompts.csv) | The evaluation prompts |

## Reproducing the pipeline

### 1. Build the dataset

The 160 training images were generated with Z-Image Turbo (with a few FLUX.2 Klein 4B images and Qwen-Image-Edit
fixes), from a shot list that spreads each class over people, poses, tasks, places, light, framing and view.
Every image was checked by eye; images with a wrong strap layout, a half-face mask, a logo, a cropped item or a
broken hand were regenerated or repaired. Each image has a short caption with the trigger word in place of the
gear's name:

| Class | Trigger word | Images |
|---|---|---|
| Welding helmet | `zxweldinghelmet` | 40 |
| Full-face respirator | `zxrespirator` | 40 |
| Ear muffs | `zxearheadset` | 40 |
| Full-body safety harness | `zxsafetyharness` | 40 |

The dataset, captions and a manifest of every image's generator, seed and full prompt are in
[`freedom-lora-sdxl/dataset/`](freedom-lora-sdxl/dataset).

![Dataset overview](freedom-lora-sdxl/images/dataset_overview.jpg)

### 2. Train in ai-toolkit

Trained with [ostris/ai-toolkit](https://github.com/ostris/ai-toolkit) on one RTX 4090 (24 GB). Config:
[`freedom_lora_config.yaml`](freedom-lora-sdxl/training/freedom_lora_config.yaml).

| Setting | LoRA 1 | LoRA 2 | LoRA 3 | **Freedom LoRA** |
|---|---|---|---|---|
| Base model | FLUX.2 Klein base 4B (qfloat8) | SDXL base 1.0 | SDXL base 1.0 | SDXL base 1.0 |
| Images | 81 | 134 | 200 | 160 |
| Rank / alpha | 32 / 32, conv 16 / 16 | 32 / 32, conv 16 / 16 | 32 / 32, conv 16 / 16 | 32 / 32, conv 16 / 16 |
| Steps, batch | 3000, 1 | 3000, 1 | 3000, 1 | 3000, 1 |
| Learning rate, optimizer | 1e-4, AdamW 8-bit | 1e-4, AdamW 8-bit | 1e-4, AdamW 8-bit | 1e-4, AdamW 8-bit |
| Noise schedule | flowmatch, weighted | DDPM, sigmoid | DDPM, sigmoid | DDPM, sigmoid |
| Caption dropout | 0.05 | 0.05 | 0.05 | 0.05 |
| Training time (first to last logged step) | 1.17 h | 1.78 h | 1.68 h | 1.70 h |

The text encoder is not trained. Freedom LoRA has 92.7 million trainable parameters (2.6% of SDXL) and the file is
177.1 MB.

### 3. Pick the checkpoint

![Freedom LoRA training loss](freedom-lora-sdxl/images/training_loss.png)

The loss is noisy, as diffusion loss usually is, so the checkpoint was judged from the sample images that
ai-toolkit made every 250 steps (below: 7 sample prompts, every 500 steps). The gear shows up from about step 500 and
settles after step 2000. The final step-3000 checkpoint is Freedom LoRA.

![Training progress](freedom-lora-sdxl/images/training_progress.jpg)

### 4. Generate in ComfyUI

| | |
|---|---|
| Workflow | [`freedom_lora_sdxl_api.json`](freedom-lora-sdxl/comfyui/freedom_lora_sdxl_api.json) (API format) |
| Models | `checkpoints/sd_xl_base_1.0.safetensors`, `loras/freedom_lora.safetensors` |
| LoRA strength | 1.0 (model and CLIP) |
| Sampling | DPM++ 2M Karras, 30 steps, CFG 7, 1024 x 1024, empty negative |

Example prompt:

```
a Black man in his 40s with dark skin, standing on a steel beam, installing a metal deck panel, wearing a yellow
zxsafetyharness with the lanyard clipped to an anchor, navy work shirt and jeans, hard hat and work gloves,
high-rise steel frame, clear blue sky, full body shot, front view
```

### 5. Evaluate

32 new test prompts (8 per class, none copied from a training caption) were run once each on all four models with
the same seed. PPE correctness and defects were scored per image by a blind AI rater; prompt matching used
VQAScore (CLIP-FlanT5-XXL) and image quality used MANIQA and MUSIQ. Everything is in
[`freedom-lora-sdxl/evaluation/`](freedom-lora-sdxl/evaluation).

| Metric | SDXL base | **Freedom LoRA** | FLUX.2 Klein 4B | Qwen-Image-Edit 20B |
|---|---|---|---|---|
| PPE correctness (%) | 27.0 | **84.5** | 55.9 | 67.4 |
| Fully correct PPE (%) | 18.8 | **59.4** | 46.9 | 59.4 |
| Usable images (%) | 18.8 | **43.8** | 43.8 | 53.1 |
| Flaw rate (%) | 15.6 | **28.1** | 12.5 | 15.6 |
| MANIQA | 0.475 | **0.461** | 0.475 | 0.412 |
| MUSIQ | 74.26 | **75.20** | 76.11 | 73.25 |
| Overall visual quality (1-5) | 3.69 | **4.06** | 4.25 | 4.53 |
| Seconds per image (RTX 4090) | 5.00 | **5.02** | 11.40 | 66.52 |
| Peak VRAM (GB) | 9.1 | **9.2** | 17.5 | 22.1 |

Freedom LoRA draws the right gear most often, at the cost and speed of plain SDXL. Its lead over SDXL
(p < 0.001) and Klein (p = 0.02) is significant; against Qwen it is not (p = 0.54), and Qwen needs 13 times the time
per image. The larger models still make cleaner scenes with fewer broken tools, which is the main thing left to
improve.

**More evaluation is yet to be done.** These results come from one run of 32 prompts with a single seed and an AI
rater. Further evaluation is planned, including more prompts and seeds, human ratings, and more varied job-site scenes.

The LoRA weights are not included in this repository because of GitHub's 100 MB file limit.

## Paper status

The ASCE conference paper has been cut to a 10-page draft (22 December 2026), which is not in this repository yet.
The paper in [`presentations_documents/`](presentations_documents) is the earlier 16-page version of 17 December 2026.
The figures of the 10-page draft are in [`Freedom_LoRA_Figures_v4.pptx`](presentations_documents/Freedom_LoRA_Figures_v4.pptx).

## Citation

```bibtex
@misc{katel2026freedomlora,
  title        = {Freedom LoRA: A Flexible, Flaw-Bounded, Parameter-Efficient Diffusion Adapter for Construction Safety-Gear Generation},
  author       = {Katel, Manish and Kamari, Mirsalar},
  year         = {2026},
  howpublished = {\url{https://github.com/Manishkatel/Freedom_LoRA}}
}
```

All images in this repository, including the training datasets, were generated by AI. None of the people shown
are real.
