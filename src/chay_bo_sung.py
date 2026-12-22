"""chay_bo_sung.py - hai phan bo sung cho ban V7.

Cach chay (tu thu muc goc cua kho):
    python src/chay_bo_sung.py            # chay ca hai phan
    python src/chay_bo_sung.py split      # chi phan 1
    python src/chay_bo_sung.py multinet   # chi phan 2

1. Chon lambda cua WL-Merge theo Q-bar tren hat giong 0-9, bao cao tren hat giong 10-19
   -> results/v7_lambda_split.json (Muc 5.6 cua bao cao).
2. Bay baseline cua thu vien multinet (goi uunet): glouvain, infomap, abacus,
   clique percolation, flat_ec, flat_nw, mdlp; moi phuong phap chay 5 lan
   -> results/multinet.json (Bang 5.1 va 5.1b cua bao cao).
   Can cai uunet (chi co ban cho Python 3.8-3.12): pip install uunet
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from exp_group import (load_layers, load_labels, lambda_split, run_method,
                       multinet_methods, wlmerge, show)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results"
D = ROOT / "data"


def data_sets():
    aucs = [str(p) for p in sorted((D / "AUCS").glob("AUCS_layer*.txt"))]
    laz = [str(p) for p in sorted((D / "Lazega").glob("Lazega_layer*.txt"))]
    return {
        "AUCS": (aucs, {"none": None}),
        "Lazega": (laz, {"office": load_labels(str(D / "Lazega/Lazega_labels_office.txt")),
                         "practice": load_labels(str(D / "Lazega/Lazega_labels_practice.txt"))}),
    }


def part_split():
    res = {}
    for name, (paths, labels) in data_sets().items():
        layers = load_layers(paths)
        first = next(iter(labels))
        r = lambda_split(layers, labels[first])
        if "practice" in labels:
            best = r["best_lambda"]
            rp = run_method(lambda L, seed=0: wlmerge(L, seed, best), layers,
                            labels["practice"], range(10, 20))
            r["report_practice"] = {"NMI": rp["NMI"], "ARI": rp["ARI"]}
        res[name] = r
        print(name, "lambda chon =", r["best_lambda"])
        show("  WL-Merge(chon)", r["report"])
    OUT.mkdir(exist_ok=True)
    json.dump(res, open(OUT / "v7_lambda_split.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("da ghi results/v7_lambda_split.json")


def part_multinet():
    res = {}
    for name, (paths, labels) in data_sets().items():
        mm = multinet_methods(paths)
        if not mm:
            print("Chua cai duoc goi uunet, bo qua phan multinet.")
            print("Cai bang lenh: pip install uunet  (can Python 3.8-3.12)")
            return
        layers = load_layers(paths)
        res[name] = {}
        for lk, truth in labels.items():
            res[name][lk] = {}
            for m, f in mm.items():
                r = run_method(f, layers, truth, seeds=range(5))
                res[name][lk][m] = r
                show(f"{name} {lk} {m}", r)
    OUT.mkdir(exist_ok=True)
    json.dump(res, open(OUT / "multinet.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("da ghi results/multinet.json")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "split"):
        part_split()
    if which in ("all", "multinet"):
        part_multinet()
