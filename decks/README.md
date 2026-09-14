# Aora — presentation decks (PDF → PPT)

Presentation-format versions of the Aora learning modules, generated from the canonical
Markdown in [`modules/`](../modules/).

## `aora-modules.en.pptx`

- **25 slides**, English — program overview + Module 1 (Agroforestry: Forest → Bean) and
  Module 2 (Supply Chain: Bean → Bar → You), then Evidence & Credentialing, Open questions
  for the China team, and Next steps.
- Generated 2026-09-14 from `modules/agroforestry/index.md` and `modules/supply_chain/index.md`
  (v0.1, 2026-06-04).
- Purpose: the **PDF → PPT** deliverable on the certification path
  (PDF → PPT · Mr. Liu certification via Evan · Mr. Cao distribution).
- **Status: first-pass DRAFT** — awaiting review on audience, language (EN vs. zh-CN), and the
  specific certification questions Mr. Liu needs answered.

## Regenerating

Built with [`python-pptx`](https://python-pptx.readthedocs.io/). The generator lives in
`scripts/build_deck.py` (or equivalent); it composes each module's sections into slides.
Regenerate and commit the `.pptx` together with any content change, mirroring the
PDF convention in the root README.
