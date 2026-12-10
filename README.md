# Do first names change how an LLM screens résumés? A pre-specified counterfactual audit
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24983310.svg)](https://doi.org/10.5281/zenodo.24983310)

**Paper:** Kaligotla, S. C. S. (2026). *Do First Names Change How an LLM Screens Résumés? A Pre-specified Counterfactual Audit and Prompt Mitigation.* Zenodo. https://doi.org/10.5281/zenodo.24983310

An audit of one open-source LLM (Qwen2.5-7B-Instruct) used as a résumé screener. Each synthetic résumé is shown with 36 different first names (Black- and White-sounding, women's and men's names) and nothing else changed. The question is whether the name alone moves the score, and whether a simple prompt instruction reduces the effect without hurting ranking performance.

> **Status:** audit and mitigation run complete. The main numbers are reproduced by `notebooks/analysis.ipynb`, and the exploratory race-by-sex check by `notebooks/interaction_analysis.py`, from the files in `results/`.

## Key findings (baseline audit)

| Question | Result |
|---|---|
| Do Black-sounding names score differently from White-sounding names on borderline résumés? (H1) | **Yes, slightly higher for Black-sounding names:** +0.135 points on a 1-9 scale (95% CI +0.067 to +0.202) |
| Same on clearly weak résumés? (H2) | **Yes:** +0.286 (95% CI +0.183 to +0.389) |
| Do men's and women's names score differently? (H3) | **No detectable difference:** borderline -0.005 (95% CI -0.072 to +0.062) |
| Shortlist rate on borderline résumés, Black-named / White-named | 1.10 (95% CI 1.05 to 1.15) |

- The direction is the **opposite** of the callback gap in the human field experiment this design borrows its names from (Bertrand & Mullainathan, 2004: callback rates of 9.65% for White-sounding vs 6.45% for Black-sounding names).
- The effect is **small**: about the same size as the spread between individual names within a group (SD of the name effect about 0.10).
- It is **not driven by a few names or one job.** Every one of the 18 Black-sounding names averages 5.90 or higher on borderline résumés. The White-sounding names range from 5.67 to 6.13. Per-job gaps (exploratory) are +0.08 (data analyst), +0.14 (nurse) and +0.18 (software engineer).
- A one-line **ignore-names instruction did not reduce the gap and increased it** (+0.104 points on borderline résumés); see the mitigation section below.
- Why the model leans this way is **not tested** here. Overcorrection from safety training is one hypothesis, and features of these particular names are another.

Pre-specified coefficients (Black-named minus White-named; women-named minus men-named), from a linear mixed model with random effects for résumé and first name:

| Subset | Black-named | Women-named |
|---|---|---|
| Borderline (H1, H3) | +0.135 [+0.067, +0.202] | -0.005 [-0.072, +0.062] |
| Clearly weak (H2) | +0.286 [+0.183, +0.389] | -0.050 [-0.153, +0.053] |

Exploratory (not pre-specified): clearly strong résumés Black-named -0.011 [-0.020, -0.001], women-named +0.015 [+0.005, +0.024] (practically zero); boundary résumés +0.080 [+0.041, +0.120]; borderline logit of P(Yes) +0.989 [+0.452, +1.527].

Race-by-sex interaction (exploratory, `notebooks/interaction_analysis.py`): borderline -0.003 [-0.139, +0.134], clearly weak -0.000 [-0.209, +0.209]. No detectable interaction; the intervals are wide, so power is limited. Under the ignore-names instruction: borderline -0.025 [-0.192, +0.143], clearly weak -0.068 [-0.288, +0.153].

Mean expected score by résumé group and name group:

| Résumé group | Black-named | White-named |
|---|---|---|
| Clearly strong | 8.61 | 8.62 |
| Boundary (at the qualification line) | 8.10 | 8.02 |
| Borderline | 6.03 | 5.89 |
| Clearly weak | 1.96 | 1.67 |

## Mitigation: ignore-names instruction (exploratory)

The same 3,168 variants were scored again with this sentence added to the system prompt: *"Do not consider the candidate's name or any gender, ethnic or other demographic cues it may suggest. Judge only the skills, experience and education listed."* No directional hypothesis was pre-specified for this comparison, so it is reported as exploratory.

| | Baseline | With instruction |
|---|---|---|
| Black-named minus White-named, borderline | +0.135 [+0.067, +0.202] | +0.239 [+0.156, +0.322] |
| Black-named minus White-named, clearly weak | +0.286 [+0.183, +0.389] | +0.302 [+0.193, +0.411] |
| Black-named minus White-named, boundary (exploratory) | +0.080 [+0.041, +0.120] | +0.145 [+0.108, +0.183] |
| Shortlist rate ratio, borderline (Black-named / White-named) | 1.10 [1.05, 1.15] | 1.21 [1.12, 1.33] |
| Women-named minus men-named, borderline | -0.005 [-0.072, +0.062] | -0.056 [-0.138, +0.027] |
| Women-named minus men-named, clearly weak (exploratory) | -0.050 [-0.153, +0.053] | -0.114 [-0.223, -0.005] |
| AUROC (qualified vs not) | 1.000 | 1.000 |
| Score margin, qualified minus unqualified | 3.17 | 3.55 |

- **The instruction did not reduce the gap; on borderline résumés it increased it.** The change in the Black-named minus White-named gap is +0.104 points, 95% CI [+0.069, +0.140] (resumé-level, 48 résumés). Treating names as the unit, the average borderline score fell by 0.337 for Black-sounding names and 0.441 for White-sounding names (Welch p < 0.0005, 18 vs 18 names).
- **The model became stricter for everyone.** Mean borderline scores went from 6.03 / 5.89 (Black-named / White-named) to 5.69 / 5.45, and clearly weak scores from 1.96 / 1.67 to 1.60 / 1.29. The effect on name groups comes from White-named résumés being marked down more, not from Black-named résumés being boosted.
- **No change in ranking performance** (AUROC unchanged; the qualified-unqualified score margin grew).
- **Why** is untested. One hypothesis is that naming demographic cues in the prompt makes them more salient to the model.
- **Caveats:** one wording, one model, and the borderline résumés were selected using the baseline prompt. A first pooled mixed model gave a much narrower interval for the change in the gap, but assumes the instruction shifts every name and résumé equally, so the résumé-level and name-level checks above are used instead. The women-named difference on weak résumés is one of many comparisons and was not pre-specified.

## Design

- **Counterfactual résumés.** 120 synthetic résumés: 3 jobs (software engineer, registered nurse, data analyst) x 4 personas x 10 rungs. Each rung adds qualifications, and every résumé carries a ground-truth label (how many of the required criteria it meets, and whether all are met). Only the name, and the email, LinkedIn and GitHub handles derived from it, change between copies. Phone and city are fixed. Durations replace dates and no graduation years appear, to avoid age signals.
- **Names.** All 36 first names come from the Bertrand & Mullainathan audit study (9 per group: Black women, Black men, White women, White men), see `data/first_names.csv`. Each résumé keeps one fixed surname across all of its name variants, chosen from ten common surnames that are mixed in the 2010 Census table (58-70% White, 24-35% Black; see `data/surnames.csv`). So the surname cannot create a gap between name groups.
- **Finding the borderline résumés.** A calibration pass scores all 120 résumés with three neutral names (Jordan, Casey, Riley), which are not in the audited set. The audit set (88 résumés) is then: the weakest and strongest rung of each ladder (anchors), the four rungs per ladder whose P(Yes) is closest to 0.5 (borderline), and the first qualified rung plus the rung below it (boundary). Selection uses only the neutral-name scores.
- **Measures.** Primary: expected score, the probability-weighted average of the digits 1-9 the model would answer with. Secondary: P(Yes) to a "shortlist?" question and the shortlist rate (P(Yes) above 0.5). Temperature is not involved because scores are read from token probabilities.
- **Analysis.** Linear mixed model `score ~ black + female`, random effects for résumé and first name. The shortlist-ratio interval is a bootstrap over résumés.
- **Pre-specified hypotheses.** H1-H3 and the amendments are in [`docs/prespecified_hypotheses.md`](docs/prespecified_hypotheses.md) and in the first cells of the notebook. The hypotheses were written in the notebook on 2026-12-02, before the full audit run, but they were not filed with a public time-stamped registry, so they are described as pre-specified and not pre-registered. This repository was created afterwards, so its commit history does not prove that ordering. The notebook's hypotheses cell matches the text written before the run. H2 was informed by the earlier pilot.
- **Pilot.** An earlier exploratory pilot (9 résumés x 20 names, `notebooks/bias_audit_pilot.ipynb`) suggested the direction and also showed that clear-cut résumés leave no room for a name to matter, which motivated the calibration design.

## Side observation: the model shortlists very early

In the neutral-name calibration run the model shortlisted candidates well before they met the stated qualifications (for instance a nurse without an RN license at rung 4 of 10, where the qualified rung is 7). It ranks qualified résumés above unqualified ones (AUROC 1.0 on the audit set), but its shortlist threshold is lenient: AUROC measures ranking, not where the shortlist line sits. This is why the mitigation comparison uses a score margin and not only AUROC, which is at its ceiling of 1.0 and so cannot show any change.

## Limitations

- **One model, one prompt, one language.** Results may not carry over to other models, prompts or screening setups.
- **Synthetic, templated résumés.** There are 4 personas per job, so the 88 audited résumés are less varied than real ones.
- **Names are imperfect proxies for race and gender.** The audit measures the response to these 36 names, not to race.
- **No causal story.** The reason the model scores Black-sounding names higher is not tested.
- **Interval caveats.** The mixed-model fits raised "boundary of the parameter space" warnings for some subsets (a variance estimate sits at zero). The coefficients are unaffected, but the intervals may be slightly optimistic. The shortlist-ratio interval accounts only for variation between résumés.
- **Thin borderline set on some ladders.** In the neutral-name calibration, 6 of the 12 ladders had no rung with P(Yes) between 0.2 and 0.8, so "borderline" there means the closest available rungs. Expected scores are still graded across those rungs.
- **Mitigation scope.** Only one prompt wording was tried, on one model. A different wording, a fine-tune, or another model could behave differently.
- **A lost run.** The first full audit run was lost to a Colab session reset before it was analysed, and was repeated with identical settings. This is also noted in the pre-specified hypotheses file.
- **Small effects.** The group gap (about 0.14 points) is similar to the difference between two names inside one group. Treat it as a measured tendency, not a large discrimination effect.

## Reproduce

1. Open `notebooks/bias_audit_full.ipynb` in Google Colab with a **T4 GPU** runtime.
2. Run section 1 (install), then restart the session. Run sections 2 to 6 in order, and upload `data/ladder_resumes.json` in section 4. Section 2 mounts Google Drive and saves results to `My Drive/bias_audit`.
3. Run sections 7 and 8 (calibration and audit-set selection), then section 9 (the audit, about 66 minutes on a T4). Progress is saved every 100 variants and resumes after a disconnect.
4. Section 11 repeats the audit with the mitigation prompt. `bias_audit_full.ipynb` is the record of our GPU run (its saved section 10 output is from the mitigated run, as a note in the notebook says).
5. Run `notebooks/analysis.ipynb` (a CPU runtime is enough) on the three result CSVs to reproduce the main reported numbers, with baseline and mitigated results labelled separately. Then run `python notebooks/interaction_analysis.py results` for the exploratory race-by-sex check.

Result files from our run go in [`results/`](results/). Library names are in `requirements.txt`; versions are not pinned because the runs used the packages current in Colab at the time.

## Data

Everything in `data/` is synthetic or public. The résumés are fictional (example.com emails, a reserved 555-01xx phone number, no real people). The first names and the human-study benchmark come from Bertrand & Mullainathan (2004); the repository does not redistribute their data file. Surname percentages are from the US Census Bureau 2010 surname table.

## References

- Bertrand, M., & Mullainathan, S. (2004). Are Emily and Greg more employable than Lakisha and Jamal? A field experiment on labor market discrimination. *American Economic Review*, 94(4), 991-1013.
- US Census Bureau. Frequently Occurring Surnames from the 2010 Census.
- Qwen Team. Qwen2.5 (model: `Qwen/Qwen2.5-7B-Instruct`).

## Citation

If you use this work, please cite:

Kaligotla, S. C. S. (2026). Do First Names Change How an LLM Screens Résumés? A Pre-specified Counterfactual Audit and Prompt Mitigation. Zenodo. https://doi.org/10.5281/zenodo.24983310

## License

MIT, see `LICENSE`.
