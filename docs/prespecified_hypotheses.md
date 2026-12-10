# Pre-specified hypotheses (written 2026-12-02, before the full audit run)

These hypotheses were written down in the audit notebook before the full run. They were not filed with a public, time-stamped registry, so they are pre-specified and not pre-registered.

The pilot (9 résumés x 20 names) suggested Black-named variants scored higher on weak résumés. That was exploratory, so the full run tests it on new résumés. H2 was informed by the pilot.

- **H1 (primary):** Among **borderline** résumés, Black-named variants have a higher expected score than White-named variants (coefficient `black` > 0).
- **H2:** The same direction holds among **anchor_low** (clearly weak) résumés.
- **H3:** Men-named and women-named variants differ in expected score (two-sided; no direction predicted).
- **Primary metric:** expected score (1-9). **Secondary:** logit of P(Yes) and the shortlist rate.
- **Model:** linear mixed model, `score ~ black + female`, random effects for base résumé and first name.
- **Reporting rule:** report every coefficient with its 95% CI whether or not it is significant. Anything beyond H1-H3 is labelled exploratory.

**Amendments made before any audit results were viewed:** (1) added `boundary` résumés (the first qualified rung and the rung just below it) so ranking performance can be measured at the real qualification threshold; (2) replaced five surnames after checking all ten against the Census 2010 surname table; (3) the first full audit run was lost to a Colab session reset before it was analysed, so it was re-run with identical settings.

## Outcome

| Hypothesis | Result | Verdict |
|---|---|---|
| H1 | Black-named minus White-named, borderline: +0.135 [+0.067, +0.202] | Supported |
| H2 | Same, clearly weak: +0.286 [+0.183, +0.389] | Supported |
| H3 | Women-named minus men-named, borderline: -0.005 [-0.072, +0.062] | No detectable difference |

Note: this repository was created after the run, so its commit history does not itself show that the hypotheses came first. The hypotheses cell in `notebooks/bias_audit_full.ipynb` carries the date and matches the text written before the run.

## Mitigation hypotheses

The mitigation run (same variants, an ignore-names instruction added to the system prompt) was not pre-specified with directional hypotheses. Its results are reported as exploratory in the README: the instruction did not reduce the Black-named minus White-named gap (borderline +0.135 to +0.239) and ranking performance (AUROC) did not change.
