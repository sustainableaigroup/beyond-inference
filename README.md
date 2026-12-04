# Beyond Inference

**Accounting for the environmental impact of AI model training and development in the absence of provider disclosure**

Boris Gamazaychikov and Sasha Luccioni, [Sustainable AI Group](https://sustainableaigroup.com/). Prepared with support from the [GenAI Footprint Alliance](https://france.publicisgroupe.com/lancement-de-lalliance-genai-footprint-par-9-grandes-entreprises-europeennes-pour-proposer-un-outil-open-source-estimant-limpact-environnemental-de-lintelligence-artificielle-generative-des-contenus/?lang=fr).

Published per-query energy figures for AI usually cover only the energy used to generate an output. This report sets out why model development (pre-training, post-training and reinforcement learning, research and failed runs, synthetic data, evaluation and red teaming, and inherited components) should be counted, reviews what providers disclose across text, image, video and audio models, and recommends a provider-level annual development ratio, allocated in proportion to serving energy.

## Versions

The latest version is always at <https://reports.sustainableaigroup.com/beyond-inference/>. Every released version is also kept, unchanged, at its own permanent URL:

| Version | Published | Permanent URL | DOI |
|---|---|---|---|
| BI-1226 | 3 December 2026 | <https://reports.sustainableaigroup.com/beyond-inference/1226/> | [10.5281/zenodo.24831801](https://doi.org/10.5281/zenodo.24831801) |

To cite the report in general, use the concept DOI [10.5281/zenodo.24831800](https://doi.org/10.5281/zenodo.24831800), which always resolves to the latest version. Please cite the specific version you used. Releases, PDFs and DOIs are listed under [Releases](https://github.com/sustainableaigroup/beyond-inference/releases). See [VERSIONING.md](VERSIONING.md) for the versioning and change-record policy.

## Related work

The provider-level development ratio is applied in SAIG's [Closed AI Emissions Calculation](https://reports.sustainableaigroup.com/ai-emissions/) ([repository](https://github.com/sustainableaigroup/ai-emissions)).

## Building locally

Install [Quarto](https://quarto.org/) 1.10.19 (the version pinned in `.github/workflows/deploy.yml`) and run `scripts/render-all.sh`. The HTML and PDF are written to `docs/`.

## License

Except where otherwise noted, the report text and original figures in this repository are licensed under the [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).

© 2026 Sustainable AI Group. You may share and adapt this material for any purpose, provided appropriate attribution is given.
