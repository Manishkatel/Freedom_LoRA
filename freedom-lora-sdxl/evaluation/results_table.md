| Category | Metric | How measured | SDXL base | **Freedom LoRA** | FLUX.2 Klein 4B | Qwen-Image-Edit 20B |
|---|---|---|---|---|---|---|
| Prompt-image matching | Overall VQAScore ↑ | Automatic | 0.877 | **0.867** | 0.912 | 0.930 |
|  | Person attribute score ↑ | Automatic | 0.797 | **0.757** | 0.770 | 0.810 |
|  | Pose/action attribute score ↑ | Automatic | 0.741 | **0.817** | 0.885 | 0.920 |
|  | Place/lighting attribute score ↑ | Automatic | 0.828 | **0.836** | 0.923 | 0.935 |
|  | Framing attribute score ↑ | Automatic | 0.822 | **0.793** | 0.876 | 0.837 |
|  | View attribute score ↑ | Automatic | 0.728 | **0.741** | 0.734 | 0.724 |
|  | PPE colour attribute score ↑ | Automatic | 0.616 | **0.696** | 0.785 | 0.797 |
| PPE correctness | PPE correctness score (%) ↑ | AI rater | 27.0 | **84.5** | 55.9 | 67.4 |
|  | Welding helmet score (%) ↑ | AI rater | 36.3 | **82.5** | 55.9 | 90.9 |
|  | Respirator score (%) ↑ | AI rater | 10.9 | **88.6** | 0.0 | 10.6 |
|  | Ear muffs score (%) ↑ | AI rater | 42.4 | **88.6** | 90.8 | 88.8 |
|  | Safety harness score (%) ↑ | AI rater | 18.5 | **78.1** | 76.9 | 79.5 |
|  | Fully correct PPE (%) ↑ | AI rater | 18.8 | **59.4** | 46.9 | 59.4 |
| Image defects | Distortion rate (%) ↓ | AI rater | 15.6 | **25.0** | 6.3 | 6.3 |
|  | Cropping rate (%) ↓ | AI rater | 0.0 | **3.1** | 6.3 | 9.4 |
|  | Overall flaw rate (%) ↓ | AI rater (derived) | 15.6 | **28.1** | 12.5 | 15.6 |
|  | Usable image rate (%) ↑ | AI rater (derived) | 18.8 | **43.8** | 43.8 | 53.1 |
| Perceptual image quality | MANIQA ↑ | Automatic | 0.475 | **0.461** | 0.475 | 0.412 |
|  | MUSIQ ↑ | Automatic | 74.26 | **75.20** | 76.11 | 73.25 |
| Human visual quality | Photorealism (1–5) ↑ | AI rater | 4.62 | **4.69** | 4.94 | 4.97 |
|  | Visual clarity (1–5) ↑ | AI rater | 4.81 | **5.00** | 5.00 | 5.00 |
|  | Anatomical quality (1–5) ↑ | AI rater | 4.50 | **4.38** | 4.88 | 4.94 |
|  | Object integrity (1–5) ↑ | AI rater | 3.47 | **3.41** | 3.78 | 4.00 |
|  | Overall visual quality (1–5) ↑ | AI rater | 3.69 | **4.06** | 4.25 | 4.53 |
| Computational efficiency | Total model parameters (B) | Model specification | 3.5 | **3.5** | 4.0 | 20.0 |
|  | Trainable parameters (M) | Model specification | 0 | **92.7** | 0 | 0 |
|  | Trainable parameters (%) | Calculated | 0% | **2.6%** | 0% | 0% |
|  | LoRA rank | Model specification | N/A | **32** | N/A | N/A |
|  | Training time (hours) ↓ | Automatic logging | N/A | **1.59** | N/A | N/A |
|  | Peak VRAM usage (GB) ↓ | Automatic monitoring | 9.1 | **9.2** | 17.5 | 22.1 |
|  | Inference time (seconds/image) ↓ | Automatic timing | 5.00 | **5.02** | 11.40 | 66.52 |
|  | Inference throughput (images/hour) ↑ | Calculated | 720 | **718** | 316 | 54 |
