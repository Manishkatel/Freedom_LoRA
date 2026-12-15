"""Build validation\\prompts\\validation_prompts_v4.csv: 32 prompts, 8 per class, 4 classes.
Rows 01-06 of each class are copied unchanged (same text and seed) from validation_prompts.csv;
rows 07-08 are new. Leg protection is not included.
"""
import csv, random
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CLASSES = {"weld": ("welding_helmet", "zxweldinghelmet", "welding helmet"),
           "resp": ("respirator", "zxrespirator", "full-face respirator"),
           "ear": ("ear_headset", "zxearheadset", "ear muff headset"),
           "harn": ("safety_harness", "zxsafetyharness", "full-body safety harness")}
NEW = [
 ("weld", "a White woman in her 40s with light skin", "kneeling", "welding a steel plate on the floor", "black", "with the visor down",
  "gray coveralls", "leather welding gloves and leather sleeves", "steel fabrication shop", "bright overhead light", "full body shot", "three-quarter view"),
 ("weld", "a Black man in his 20s with dark skin", "standing", "welding a steel column splice", "green", "with the visor down",
  "brown canvas jacket and work pants", "welding gloves", "multi-story steel frame", "overcast daylight", "three-quarter body shot", "front view"),
 ("resp", "an East Asian man in his 50s with light skin", "standing", "spraying insulation foam on a wall", "white", "with pink filter cartridges, sealed over the face",
  "white coveralls", "nitrile gloves", "attic under renovation", "portable work light", "three-quarter body shot", "three-quarter view"),
 ("resp", "a Latina woman in her 30s with medium skin", "bending forward", "sweeping concrete dust with a broom", "gray", "with yellow filter cartridges, sealed over the face",
  "navy hoodie and cargo pants", "hard hat and work gloves", "warehouse under construction", "soft daylight from windows", "full body shot", "side view"),
 ("ear", "a White man in his 50s with fair skin", "standing", "cutting a steel pipe with a chop saw", "orange", "over both ears",
  "navy work shirt and jeans", "safety glasses and work gloves", "steel fabrication shop", "fluorescent light", "medium shot", "front view"),
 ("ear", "a South Asian man in his 30s with medium brown skin", "standing", "nailing roof trusses with a nail gun", "red", "over both ears",
  "gray t-shirt and khaki work pants", "hard hat and safety glasses", "wood-framed house under construction", "bright midday sun", "three-quarter body shot", "three-quarter view"),
 ("harn", "a Middle Eastern man in his 50s with light-medium skin", "standing", "painting a steel beam with a roller", "orange", "with the lanyard clipped to an anchor",
  "white painter overalls", "hard hat and work gloves", "steel bridge girder", "overcast daylight", "full body shot", "three-quarter view"),
 ("harn", "a Black woman in her 40s with medium brown skin", "standing on scaffolding", "installing a window frame", "yellow", "with the lanyard clipped to an anchor",
  "gray work jacket and jeans", "hard hat and safety glasses", "building facade under construction", "late afternoon sun", "three-quarter body shot", "rear view"),
]
def art(w): return "an" if w[0].lower() in "aeiou" else "a"
def main():
    old = [r for r in csv.DictReader(open(ROOT/"prompts"/"validation_prompts.csv", encoding="utf-8")) if r["class"] != "leg_protection"]
    assert len(old) == 24
    rng = random.Random(20261127); out = list(old); cnt = {"weld": 6, "resp": 6, "ear": 6, "harn": 6}
    pref = {"weld": "val_weld", "resp": "val_resp", "ear": "val_ear", "harn": "val_harn"}
    for (c, person, pose, action, colour, suffix, cloth, extra, place, light, framing, view) in NEW:
        cname, tok, plain = CLASSES[c]; cnt[c] += 1
        tail = f"{cloth}, {extra}, {place}, {light}, {framing}, {view}"
        out.append({"id": f"{pref[c]}_{cnt[c]:02d}", "class": cname,
            "prompt_lora": f"{person}, {pose}, {action}, wearing {art(colour)} {colour} {tok} {suffix}, {tail}",
            "prompt_base": f"{person}, {pose}, {action}, wearing {art(colour)} {colour} {plain} {suffix}, {tail}",
            "seed": rng.randint(1, 2**31 - 1), "attr_person": person, "attr_pose_action": f"a person {pose}, {action}",
            "attr_place_light": f"{art(place)} {place}, {light}", "attr_framing": f"a {framing} of one person",
            "attr_view": f"a person seen in {view}", "attr_ppe_colour": f"a person wearing {art(colour)} {colour} {plain}"})
    order = {"welding_helmet": 0, "respirator": 1, "ear_headset": 2, "safety_harness": 3}
    out.sort(key=lambda r: (order[r["class"]], r["id"]))
    p = ROOT/"prompts"/"validation_prompts_v4.csv"
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
    print("wrote", len(out), p)
if __name__ == "__main__": main()
