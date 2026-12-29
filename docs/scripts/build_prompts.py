"""Write docs/static/js/prompts.js: the 32 test prompts with each model's PPE score, usable flag and reviewer note.

Usage: python docs/scripts/build_prompts.py <repo root> docs/static/js/prompts.js
"""
import csv, json, sys
R, out = sys.argv[1], sys.argv[2]
ev = R + '/freedom-lora-sdxl/evaluation/ratings.csv'
rows = list(csv.DictReader(open(ev, encoding='utf-8')))
m = {'sdxl_base':'sdxl','freedom_lora':'freedom','flux2_klein_4b':'klein','qwen_image_edit':'qwen'}
rat = {}
for r in rows:
    k = m.get(r['model'], r['model'])
    rat.setdefault(r['id'], {})[k] = {'s': int(float(r['ppe_score'])), 'u': int(r['usable']), 'n': r['ppe_note']}
data = []
for p in csv.DictReader(open(R + '/freedom-lora-sdxl/results/test_prompts.csv', encoding='utf-8')):
    data.append({'id': p['id'], 'cls': p['class'], 'prompt': p['prompt_lora'], 'r': rat.get(p['id'], {})})
open(out, 'w', encoding='utf-8').write('window.PROMPTS = ' + json.dumps(data, ensure_ascii=False) + ';\n')
print(len(data), list(data[0]['r'].keys()))
