# Figures

`disclosure.html` is Figure 1 (section 5): the share of AI models published 2023-2026 with recorded training compute, training time or GPU-hours, training hardware and post-training compute, by output and release type. The report embeds it on the web page; the PDF uses `disclosure-compute.png`.

Rebuild both from a fresh Epoch AI download:

    python3 scripts/build_disclosure_figure.py path/to/all_ai_models.csv --png

Edit `disclosure-template.html`, not the built file. `disclosure-data.json` holds the group counts behind the figure.

Data: Epoch AI, "Data on AI models", https://epoch.ai/data/ai-models, downloaded December 3, 2026, licensed under CC BY 4.0. Changes by Sustainable AI Group: models grouped by output and release type using the rules in the build script, with counts of models that have each kind of training information. Epoch AI has not reviewed or endorsed this analysis.
