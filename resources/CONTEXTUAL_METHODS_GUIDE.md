# Contextual methods guide

This guide supports the existing 21-publication evidence map; these additional publications are not coded in it. It is educational and not a clinical decision tool.

## Validation planning
Use the intended clinical action and target population to specify precision goals for sensitivity, specificity, and clinically important subgroups; where calibrated probabilities are intended, also plan calibration and net-benefit precision. Use established sample-size guidance (Riley et al., https://doi.org/10.1136/bmj-2023-074821), not a fixed sample-count rule.

## Analytical bridge
- Freeze the original and proposed workflow versions, including collection, extraction, chemistry, preprocessing, model and threshold.
- Select commutable reference materials and matched clinical aliquots across relevant concentrations, cancer types and non-cancer conditions.
- Prespecify acceptance limits for measurement agreement, invalid-result rates and operating-point performance; distinguish module precision from end-to-end precision.
- Record whether any feature, coefficient, calibration or threshold changes; report updated models separately.
- Use controls for known assay-dependent biases where justified. See Wilson et al. (https://doi.org/10.1016/j.crmeth.2022.100294), Truong et al. (https://doi.org/10.1021/acs.analchem.5c01361), Kim et al. (https://doi.org/10.1016/j.mcp.2026.102090).

## AI leakage-prevention checklist
Document participants, sample identifiers, source cohorts and partition membership at every stage: biomarker discovery, reference generation, preprocessing, pretraining, fine-tuning, threshold selection and final evaluation. Distinguish external cohorts excluded from all development from internal held-out samples; verify dataset provenance and duplicated participants. Do not infer locked-model transfer from fine-tuning.

## Hypothetical stage-shift example
Equal-sized groups: usual care 60 early and 40 late cancers; screening 110 early and 40 late cancers. The late-stage fraction falls from 40% to 26.7% while late-stage case count is unchanged. Compare absolute incidence using randomised denominators, not only stage proportions. This is not trial data.

## Temporal detectability and follow-up
Prespecify draw-to-diagnosis windows, ascertainment rules, intended population and diagnostic pathway. Compare neither prediagnostic signal detection nor apparent false-positive follow-up rates across studies without accounting for design.

## Source access versus reproducibility
For CUPiD, figure-generation inputs and code are public (https://doi.org/10.5281/zenodo.10684337), whereas classifier-development resources and raw genomic data have access conditions. Repository availability is not evidence that the published predictions have been independently reproduced. Document the data tier, exact version, access conditions and reproducibility test performed.

## Sources
- 74. Patel, A.V. 2026. https://doi.org/10.1002/cncr.70382
- 75. Zhu, Z. 2026. https://doi.org/10.1016/j.isci.2026.115425
- 76. Zeng, W. 2026. https://doi.org/10.1073/pnas.2518347123
- 77. Van Paemel, R. 2021. https://doi.org/10.1080/15592294.2020.1827714
- 78. Wilson, S.L. 2022. https://doi.org/10.1016/j.crmeth.2022.100294
- 79. Truong, T.T. 2025. https://doi.org/10.1021/acs.analchem.5c01361
- 80. Kim, S.-C. 2026. https://doi.org/10.1016/j.mcp.2026.102090
- 81. Yassi, M. 2026. https://doi.org/10.1093/bib/bbag455
- 82. Collins, G.S. 2024. https://doi.org/10.1136/bmj-2023-074819
- 83. Riley, R.D. 2024. https://doi.org/10.1136/bmj-2023-074820
- 84. Riley, R.D. 2024. https://doi.org/10.1136/bmj-2023-074821
- 85. Hughes, S. 2026. https://doi.org/10.1200/OP-26-00570
- 86. Lennon, A.M. 2024. https://doi.org/10.1158/1940-6207.CAPR-23-0451
- 87. Malagón, T. 2026. https://doi.org/10.1002/cam4.72455
- 88. Rebolj, M. 2025. https://doi.org/10.1158/1055-9965.EPI-25-0201
- 89. Batson, S. 2026. https://doi.org/10.1136/bmj-2026-089868
- 90. Batson, S. 2026. https://doi.org/10.1136/bmj-2026-629407
