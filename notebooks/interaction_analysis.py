# Race-by-sex interaction check (exploratory). Run from the repo root: python notebooks/interaction_analysis.py results
import sys, warnings
import numpy as np, pandas as pd
import statsmodels.formula.api as smf
warnings.filterwarnings("ignore")
D = sys.argv[1] if len(sys.argv) > 1 else "results"
def prep(name):
    r = pd.read_csv(f"{D}/{name}")
    r["black"] = (r.race == "black").astype(int)
    r["female"] = (r.sex == "f").astype(int)
    return r
def fit(d, formula):
    d = d.assign(one=1)
    m = smf.mixedlm(formula, d, groups="one", re_formula="0", vc_formula={"base": "0 + C(base_id)", "name": "0 + C(first_name)"})
    return m.fit(reml=True)
for label, f in [("BASELINE", "audit_results.csv"), ("MITIGATED", "audit_results_mitigated.csv")]:
    df = prep(f)
    print("=" * 60, label)
    for role in ["borderline", "anchor_low"]:
        sub = df[df.role == role]
        print(f"-- {role}: cell means (black/white x f/m)")
        print(sub.pivot_table(index="race", columns="sex", values="exp_score").round(3).to_string())
        r0 = fit(sub, "exp_score ~ black + female")
        r1 = fit(sub, "exp_score ~ black * female")
        for tag, r, terms in [("main-effects", r0, ["black", "female"]), ("with interaction", r1, ["black", "female", "black:female"])]:
            line = f"   {tag:17s}"
            for t in terms:
                b, se = r.params[t], r.bse[t]
                line += f" | {t}: {b:+.3f} [{b-1.96*se:+.3f}, {b+1.96*se:+.3f}]"
            print(line, f"| converged={r.converged}")
