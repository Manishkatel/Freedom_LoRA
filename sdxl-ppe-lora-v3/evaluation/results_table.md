| Evaluation category | Metric | Evaluation type | SDXL Base | SDXL + LoRA 3 | FLUX.2 Klein 4B | Qwen-Image-Edit 2511 (20B) |
|---|---|---|---|---|---|---|
| Prompt-image matching | Overall VQAScore ↑ | Automatic | 0.864 | 0.864 | 0.898 | 0.918 |
| Prompt-image matching | Person attribute score ↑ | Automatic | 0.809 | 0.795 | 0.758 | 0.796 |
| Prompt-image matching | Pose/action attribute score ↑ | Automatic | 0.730 | 0.814 | 0.867 | 0.930 |
| Prompt-image matching | Place/lighting attribute score ↑ | Automatic | 0.805 | 0.806 | 0.915 | 0.940 |
| Prompt-image matching | Framing attribute score ↑ | Automatic | 0.839 | 0.821 | 0.873 | 0.850 |
| Prompt-image matching | View attribute score ↑ | Automatic | 0.730 | 0.749 | 0.738 | 0.717 |
| Prompt-image matching | PPE colour attribute score ↑ | Automatic | 0.579 | 0.647 | 0.795 | 0.809 |
| PPE correctness | Correct PPE rate (%) ↑ | AI rater, blind | 10.0 | 76.7 | 36.7 | 60.0 |
| PPE correctness | Welding helmet accuracy (%) ↑ | AI rater, blind | 16.7 | 100.0 | 50.0 | 100.0 |
| PPE correctness | Respirator accuracy (%) ↑ | AI rater, blind | 0.0 | 100.0 | 0.0 | 33.3 |
| PPE correctness | Ear muffs accuracy (%) ↑ | AI rater, blind | 16.7 | 83.3 | 66.7 | 83.3 |
| PPE correctness | Safety harness accuracy (%) ↑ | AI rater, blind | 16.7 | 100.0 | 66.7 | 83.3 |
| PPE correctness | Leg protection accuracy (%) ↑ | AI rater, blind | 0.0 | 0.0 | 0.0 | 0.0 |
| Image defects | Distortion rate (%) ↓ | AI rater, blind | 20.0 | 23.3 | 6.7 | 10.0 |
| Image defects | Cropping rate (%) ↓ | AI rater, blind | 6.7 | 16.7 | 0.0 | 6.7 |
| Image defects | Unrealism rate (%) ↓ | AI rater, blind | 0.0 | 0.0 | 0.0 | 0.0 |
| Image defects | Overall flaw rate (%) ↓ | Human-derived (AI rater, blind) | 26.7 | 40.0 | 6.7 | 16.7 |
| Image defects | Usable image rate (%) ↑ | Human-derived (AI rater, blind) | 6.7 | 53.3 | 36.7 | 46.7 |
| Perceptual image quality | MANIQA ↑ | Automatic | 0.469 | 0.485 | 0.469 | 0.421 |
| Perceptual image quality | MUSIQ ↑ | Automatic | 74.77 | 75.47 | 76.32 | 73.59 |
| Human visual quality | Photorealism (1–5) ↑ | AI rater, blind | 3.70 | 3.97 | 4.33 | 4.57 |
| Human visual quality | Visual clarity (1–5) ↑ | AI rater, blind | 4.07 | 4.07 | 4.40 | 4.30 |
| Human visual quality | Anatomical quality (1–5) ↑ | AI rater, blind | 3.90 | 3.83 | 3.97 | 4.00 |
| Human visual quality | Object integrity (1–5) ↑ | AI rater, blind | 2.97 | 3.23 | 3.50 | 3.70 |
| Human visual quality | Overall visual quality (1–5) ↑ | AI rater, blind | 3.30 | 3.50 | 3.87 | 3.90 |
| Computational efficiency | Total model parameters (B) | Model specification | 3.5 | 3.5 | 4.0 | 20.0 |
| Computational efficiency | Trainable parameters (M) | Model specification | 0 | 92.7 | 0 | 0 |
| Computational efficiency | Trainable parameters (%) | Calculated | 0% | 2.6% | 0% | 0% |
| Computational efficiency | LoRA rank | Model specification | N/A | 32 | N/A | N/A |
| Computational efficiency | Training time (hours) ↓ | Automatic logging | — | 1.68 | N/A | N/A |
| Computational efficiency | Peak VRAM usage (GB) ↓ | Automatic monitoring | 9.2 | 9.2 | 17.5 | 21.9 |
| Computational efficiency | Inference time (seconds/image) ↓ | Automatic timing | 5.02 | 5.01 | 11.49 | 68.06 |
| Computational efficiency | Inference throughput (images/hour) ↑ | Calculated | 717 | 719 | 313 | 53 |
