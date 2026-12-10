"""Group-aware split: all prompts from one template_id land in the same split."""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path


def main(src: str, out_dir: str, seed: int = 42, ratios=(0.7, 0.15, 0.15)) -> None:
    rows = [json.loads(l) for l in Path(src).read_text().splitlines() if l.strip()]
    groups = defaultdict(list)
    for r in rows:
        groups[r.get("template_id", r["prompt_id"])].append(r)
    keys = sorted(groups)
    random.Random(seed).shuffle(keys)
    n = len(keys)
    cut1, cut2 = int(n * ratios[0]), int(n * (ratios[0] + ratios[1]))
    splits = {"train": keys[:cut1], "val": keys[cut1:cut2], "test": keys[cut2:]}
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for name, ks in splits.items():
        recs = [r for k in ks for r in groups[k]]
        if name == "test":
            recs = [r for r in recs if r.get("label_source", "human") == "human"]
        (out / f"{name}.jsonl").write_text("\n".join(json.dumps(r) for r in recs))
        print(f"{name}: {len(recs)}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
