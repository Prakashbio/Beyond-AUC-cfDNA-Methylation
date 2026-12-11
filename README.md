# Beyond AUC — cfDNA methylation classifier validation toolkit

Version 1.0.0-rc.19 (public release candidate; no formal tagged release yet). Associated critical narrative review: Beyond AUC. Authors: Prakash Lingasamy and Vijayachitra Modhukur, University of Tartu.

This companion provides an illustrative 21-publication, 13-domain evidence map, codebook, source-linked decisions, fillable Validation Passport, hypothetical screening calculator, examples and historical timeline. It is not a systematic review, validated quality score, guideline or clinical decision tool. Both authors report manual verification and approval of the evidence assessment; formal independent blinded duplicate coding was not performed. Missing evidence is not proof of failure. No patient-level data or third-party publisher PDFs are included.

## Use
The two website entry points are `index.html` (scientific framework, six-phase roadmap, evidence explorer, timeline and Validation Passport) and `calculator.html` (operating-point calculator). For a local HTTP preview, run `python -m http.server 8000` here and open `http://localhost:8000/`.

Open `index.html` in this folder or serve it as a static site. Calculations and passport entries run locally. Optional passport draft saving uses browser storage, is disabled by default, and can be cleared; do not enter patient-identifiable or confidential research information. The calculator includes illustrative presets and comparison scenarios; the evidence explorer supports filtered CSV export. From a clean checkout, run `python verify_toolkit.py` to validate all embedded scientific datasets, local links, scenario mathematics and SHA-256 manifest. Install Node.js for the optional JavaScript syntax check. The original `verify_resource.py` and `recalculate_evidence_counts.py` in `resources/` remain available. The matrix, codebook and source decisions use the existing 273 author-verified classifications. The calculator and worked example are hypothetical, not empirical estimates.

## Citation and versions
After both authors approve release and the article is published, cite the article for its scientific framework. For exact code, data or template reuse also cite the GitHub release tag, commit SHA and release URL. A separate repository DOI is not planned. The public interactive website is available at https://prakashbio.github.io/Beyond-AUC-cfDNA-Methylation/. Until a tagged release exists, cite the exact repository commit. Update the article citation metadata when its DOI is assigned. Never represent a prospective URL or draft as a live publication.

## Rights and release
Original software is covered by the existing [MIT licence](LICENSE). Both authors have approved [CC BY 4.0 for original scientific resources](LICENSE-SCIENTIFIC-RESOURCES.md), subject to institutional and third-party rights clearance. The repository is public; formal release and outstanding rights checks remain separate. See LICENSING_PENDING.md for outstanding rights checks. Keep all internal review records, publisher PDFs and unapproved manuscript files out of the public repository. The authors must approve the formal tagged release, and record substantive corrections in the changelog. Do not overwrite the version associated with the article.

## Contextual methodological update
See resources/CONTEXTUAL_METHODS_GUIDE.md for validation planning, analytical bridging, AI leakage checks and a hypothetical stage-shift example.
