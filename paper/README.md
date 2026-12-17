# LLMPolyPQC — Paper

**Status**: Skeleton (draft)
**Version**: v1.0
**Last updated**: 2026-12-16

## Sections

1. [00_abstract.md](00_abstract.md)
2. [01_introduction.md](01_introduction.md)
3. [02_related_work.md](02_related_work.md)
4. [03_methodology.md](03_methodology.md)
5. [04_results.md](04_results.md)
6. [05_discussion.md](05_discussion.md)
7. [06_threats_to_validity.md](06_threats_to_validity.md)
8. [07_conclusion.md](07_conclusion.md)
9. [08_future_work.md](08_future_work.md)

## Key Data

- Corpus: 160 ok artifacts (180 generated)
- Model: Gemini 3.5 Flash-Lite
- Pass rate: 160/160 (100%)
- 5 languages × 3 tasks × 12 runs
- Protocol: v1.0 (frozen)

## Authors

TBD

## Target Venues

- arXiv (cs.CR / cs.SE)
- IEEE S&P (Workshop)
- USENIX Security
- ACM CCS

## Citation

TBD (after submission)

## PDF

- **[LLMPolyPQC_v1.0.pdf](LLMPolyPQC_v1.0.pdf)** — full paper
  - 26 pages, 404 KB
  - 9 sections + 7 figures
  - Built with WeasyPrint from Markdown sources
  - Cover page + page numbers + headers
- [LLMPolyPQC_v1.0.html](LLMPolyPQC_v1.0.html) — HTML source (debugging)
- [build_pdf.py](build_pdf.py) — build script (WeasyPrint)

## Rebuild

```
python3 paper/build_pdf.py
# → paper/LLMPolyPQC_v1.0.pdf
```


---

## DOI & Citation

- **DOI**: [10.6084/m9.figshare.35342395](https://doi.org/10.6084/m9.figshare.35342395)
- **Pre-registration**: [AsPredicted #332,258](https://aspredicted.org/he64nd.pdf)
- **OSF Registration**: [10.17605/OSF.IO/TCYM7](https://doi.org/10.17605/OSF.IO/TCYM7)
- **Zenodo**: [10.5281/zenodo.25273865](https://doi.org/10.5281/zenodo.25273865)

- **GitHub**: [github.com/gitdeeper16/LLMPolyPQC](https://github.com/gitdeeper16/LLMPolyPQC)
- **Website (primary)**: [gitdeeper16.github.io/LLMPolyPQC](https://gitdeeper16.github.io/LLMPolyPQC/)
- **Website (backup)**: [llmpolypqc.netlify.app](https://llmpolypqc.netlify.app/)

### BibTeX

```bibtex
@software{llmpolypqc2026,
  title     = {LLMPolyPQC: A Measurement Framework for Evaluating
               LLM-Generated PQC Migration Artifacts},
  author    = {Baladi, Samir},
  year      = {2026},
  version   = {1.0},
  doi       = {10.6084/m9.figshare.35342395},
  url       = {https://doi.org/10.6084/m9.figshare.35342395},
  license   = {MIT}
}
```

