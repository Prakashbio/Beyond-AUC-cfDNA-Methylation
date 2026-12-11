# Operating-point projection and worked passport

This is an educational companion to Section 3 and Supplementary Table S2 of Beyond AUC. It is not a clinical decision tool, validated prediction model, screening recommendation or empirical dataset.

For N people, cancer prevalence p, sensitivity Se and specificity Sp, expected TP = NpSe, FN = Np(1−Se), FP = N(1−p)(1−Sp), TN = N(1−p)Sp. PPV = TP/(TP+FP), NPV = TN/(TN+FN); a zero denominator is undefined. Expected counts can be fractional. A projected positive test is not necessarily an invasive procedure, cancer diagnosis or evidence of benefit.

The assumptions of stable sensitivity and specificity across populations are illustrative only. Case mix, stage, measurement and follow-up can alter both. This calculator does not estimate confidence intervals, competing risks, repeated-round performance, overdiagnosis or clinical utility; those require appropriate data and designs. The example passport explicitly records untested fields rather than imputing evidence.

- Open `../calculator.html` locally in a browser (no network or external libraries).
- Run `python operating_point_calculator.py --n 100000 --prevalence 0.005 --sensitivity 0.5 --specificity 0.99` (use proportions, not percentages).
- `illustrative_operating_points.csv` contains 16 synthetic scenarios varying prevalence and specificity while holding sensitivity fixed at 50%.
- `worked_validation_passport_example.csv` demonstrates the 19 reporting fields. It is not a completed study assessment or another publication in the matrix.

After publication, cite the associated article and the specific GitHub release tag and commit used. The repository and companion site are publicly accessible; cite the exact commit until a formal release is available. See the repository licence notices for scope and exclusions.
