# Freedom LoRA project page

A static project page for the Freedom LoRA paper, built from the
[Academic Project Page Template](https://github.com/eliahuhorwitz/Academic-project-page-template).
It is plain HTML, CSS and JavaScript with no build step.

## View it locally

```
cd docs
python serve.py          # http://localhost:8001
```

## Deploy on Vercel

1. In Vercel, choose **Add New > Project** and import `Manishkatel/Freedom_LoRA`.
2. Leave the settings as they are and press **Deploy**. The `vercel.json` in the repository root tells Vercel
   there is no build step and that the site is in `docs/`.

If Vercel ever shows a 404, open **Settings > Build and Deployment**, set **Root Directory** to `docs`,
set **Framework Preset** to **Other**, and redeploy.

The same folder also works with GitHub Pages (**Settings > Pages > Deploy from a branch > main /docs**).

## What is here

| Path | What it is |
|---|---|
| `index.html` | the page |
| `static/images/fig1.jpg` ... `fig6.jpg` | Figures 1 to 6 of the 10-page paper |
| `static/images/freedom_*.jpg` | the 32 Freedom LoRA test images, resized |
| `static/images/sdxl_*`, `klein_*`, `qwen_*` | the same 32 prompts on SDXL base, FLUX.2 Klein 4B and Qwen-Image-Edit |
| `static/js/prompts.js` | the 32 test prompts with each model's PPE score, usable flag and reviewer note |
| `static/pdfs/paper.pdf` | the 10-page paper (22 December 2026 draft) |
| `scripts/` | the scripts that made the images and `prompts.js` from this repository |
| `serve.py` | a small local server |
