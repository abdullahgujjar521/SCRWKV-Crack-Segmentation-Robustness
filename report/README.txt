SCRWKV university research report -- official IEEEtran conference template
Authors: Muhammad Abdullah (23i-2641), Taha Khan (23i-2647), Rehan Ahmad (23i-2551)
FAST-NUCES Islamabad, Department of Artificial Intelligence and Data Science

Format: \documentclass[conference]{IEEEtran}
IEEEtran.cls is included unmodified from the official CTAN distribution:
https://mirrors.ctan.org/macros/latex/contrib/IEEEtran/IEEEtran.cls
No geometry, multicol, title-layout overrides, or manually imitated IEEE headings.
This is a university report formatted with IEEEtran, not a claim of IEEE publication.

Literature and citations:
15 bibliography entries; 11 published conference/journal papers.
The literature review discusses the assigned SCRWKV manuscript and 10 published
related papers; AdamW supports the optimizer discussion. Publication venues replace preprint metadata
where verified (e.g., Vision-RWKV: ICLR 2025).
The assigned SCRWKV manuscript is separately identified as an arXiv source because
its proceedings entry was not independently verified. Three repository/data sources
are explicitly implementation/dataset records, not peer-reviewed papers.
See reference_verification.csv for primary proceedings/publisher/DOI source links.

Compile:
Overleaf: New Project > Upload Project > upload this ZIP; main document = main.tex.
Use pdfLaTeX (standard IEEEtran) or XeLaTeX. Local: tectonic -X compile main.tex.
The bibliography style is IEEEtran; all 15 entries are cited in the text.

Contents:
main.tex, references.bib, IEEEtran.cls, main.pdf, figures/, data/,
reference_verification.csv, Requirements_Coverage.txt, prepare_figures.py.
Metrics are unchanged from verified experimental CSVs. No additional experiments,
confidence intervals, seeds, compression results or publication claims are invented.
The source ZIP does not contain trained model weights.
