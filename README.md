# Aora

**Mentors and children co-creating the future — through cacao.**

Aora is an experiential learning program built on the [Agroverse](https://agroverse.shop)
supply chain and the [TrueSight DAO Lineage](https://truesight.me/lineage.html)
credentialing engine. Children and industry leaders learn side by side, with content
designed so the core of every exercise can be understood by a six-year-old —
through the senses: **see, smell, taste, hear, create**.

This repository holds the **curriculum source of truth**: learning modules as
Markdown (canonical) with generated PDFs for offline distribution.

## Modules

| # | Module | Arc | Source | PDF |
|---|--------|-----|--------|-----|
| 1 | **Agroforestry** | Forest → dried bean | [`modules/agroforestry/index.md`](modules/agroforestry/index.md) | [`pdfs/aora-module-agroforestry.en.pdf`](pdfs/aora-module-agroforestry.en.pdf) |
| 2 | **Supply Chain** | Bag → bar → you | [`modules/supply_chain/index.md`](modules/supply_chain/index.md) | [`pdfs/aora-module-supply-chain.en.pdf`](pdfs/aora-module-supply-chain.en.pdf) |

A third module — *Market Sensitivity & Design Thinking (See, Solve, Be)* — is
authored separately by Mr. Cao and is not in this repository.

## Design principles

1. **Exercises are atomic.** Every exercise is a self-contained, tagged unit
   (setting, senses, duration, materials, fallbacks). Modules are the
   human-readable packaging; any session engine — Kaon's GO application or an
   LLM-driven generator — can recompose the same atoms into live sessions.
2. **Setting-aware.** The same module runs in five settings — **farm, kitchen,
   workshop (office/library, no fire), factory, warehouse** — with explicit live
   versions and sensory fallbacks per exercise.
3. **Six-year-old test.** Each exercise leads with a one-sentence *big idea* a
   six-year-old can repeat back. Depth for older children and mentors layers on
   top, never instead.
4. **PDF is the offline artifact.** GitHub and Google services are unreliable in
   some regions (notably mainland China); the generated PDFs are the
   distribution format there (WhatsApp / Feishu / print).

## Bilingual convention

- English is canonical: `modules/<module>/index.md`, authored here.
- Simplified Chinese lives next to it: `modules/<module>/index.zh-CN.md`,
  owned and translated by the China partner team (Jerri). Structure (headings,
  exercise IDs, tables) must mirror the English file so the two stay diffable.
- PDFs are generated per language: `pdfs/<name>.en.pdf`, `pdfs/<name>.zh-CN.pdf`.

## Building the PDFs

```bash
python3 scripts/build_pdfs.py        # regenerates pdfs/ from modules/
```

Requires `markdown` and `weasyprint` (`pip install markdown weasyprint`).
Regenerate and commit PDFs in the same PR as any content change.

## Roadmap

Tracked in [`agentic_ai_context/AORA_EXPERIENCE_PLAN.md`](https://github.com/TrueSightDAO/agentic_ai_context/blob/main/AORA_EXPERIENCE_PLAN.md).
Fast follow: `data/exercises.json` + a setting-aware session generator published
at **experience.agroverse.shop** (pattern: [capoeira.agroverse.shop](https://capoeira.agroverse.shop)).

## Related

- [TrueSight DAO Lineage](https://truesight.me/lineage.html) — the credentialing engine Aora instantiates
- [Agroverse](https://agroverse.shop) — the real supply chain every exercise touches
- [capoeira.agroverse.shop](https://capoeira.agroverse.shop) — the session-generator pattern the fast follow mirrors
