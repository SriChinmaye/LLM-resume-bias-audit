# Results files

Copy these three files here from `My Drive/bias_audit` (Google Drive):

- `calibration_results.csv`: neutral-name scores for all 120 résumés (360 rows)
- `audit_results.csv`: baseline audit, 3,168 rows
- `audit_results_mitigated.csv`: audit with the ignore-names instruction (same variants, with the ignore-names instruction)

`notebooks/analysis.ipynb` reads these files.

Columns: `base_id, job_type, persona, rung, n_req_met, qualified, role, race, sex, first_name, last_name, exp_score, argmax_score, digit_mass, p_yes`.
All rows are model scores for synthetic résumés; no personal data.
