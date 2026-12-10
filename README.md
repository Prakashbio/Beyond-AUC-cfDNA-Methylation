# Beyond AUC — cfDNA methylation classifier validation toolkit

Version 1.0.0-rc.17 (author-review candidate; not publicly released). Associated critical narrative review: Beyond AUC. Authors: Prakash Lingasamy and Vijayachitra Modhukur, University of Tartu.

This companion provides an illustrative 21-publication, 13-domain evidence map, codebook, source-linked decisions, fillable Validation Passport, hypothetical screening calculator, examples and historical timeline. It is not a systematic review, validated quality score, guideline or clinical decision tool. Both authors report manual verification and approval of the evidence assessment; formal independent blinded duplicate coding was not performed. Missing evidence is not proof of failure. No patient-level data or third-party publisher PDFs are included.

## Use
The two website entry points are `index.html` (evidence explorer, timeline and Validation Passport) and `calculator.html` (operating-point calculator). For a local HTTP preview, run `python -m http.server 8000` here and open `http://localhost:8000/`.

Open `index.html` in this folder or serve it as a static site. Calculations and passport entries run locally; do not enter patient information. Run `python verify_resource.py` and `python recalculate_evidence_counts.py` in `resources/` (standard library). The matrix, codebook and source decisions use the existing 273 author-verified classifications. The calculator and worked example are hypothetical, not empirical estimates.

## Citation and versions
After both authors approve release and the article is published, cite the article for its scientific framework. For exact code, data or template reuse also cite the GitHub release tag, commit SHA and release URL. A separate repository DOI is not planned. GitHub Pages is the intended public interactive interface; historical release files are versioned separately. Update the article citation metadata when its DOI is assigned. Never represent a prospective URL or draft as a live publication.

## Rights and release
An MIT LICENSE file has been added by the repository owner. Before public release, confirm its copyright attribution and intended scope with both authors and any relevant rights holders. The proposed final arrangement is MIT for original code and CC BY 4.0 for author-created text, figures and derived data/templates, subject to approval. This candidate documentation does not grant any additional licence. See LICENSING_PENDING.md. Keep all internal review records, publisher PDFs and unapproved manuscript files out of the public repository. The authors must approve the release, and record substantive corrections in the changelog. Do not overwrite the version associated with the article.

## Contextual methodological update
See resources/CONTEXTUAL_METHODS_GUIDE.md for validation planning, analytical bridging, AI leakage checks and a hypothetical stage-shift example.
