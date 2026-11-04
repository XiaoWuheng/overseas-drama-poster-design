<p align="center"><img src="docs/cover.svg" alt="From script to key art: concept, composition, lettering, review" width="100%"></p>

# Overseas Drama Poster Design

**Turn character relationships into composition, and the title into part of the design.**

[简体中文](README.md) · English · [MIT License](LICENSE)

An Agent Skill for live-action short-drama key art. Provide a script, the exact title and character references. The workflow develops a story-specific visual idea, designs portrait or landscape compositions and title lettering, then reviews the actual generated images.

## Install

In Codex:

```text
Use $skill-installer to install from:
https://github.com/XiaoWuheng/overseas-drama-poster-design
Skill path: skills/overseas-drama-poster-design
```

Or use the [skills CLI](https://github.com/vercel-labs/skills), with its required Node.js version:

```bash
npx skills add XiaoWuheng/overseas-drama-poster-design --skill overseas-drama-poster-design -a codex
```

For a manual project install, copy the entire skill directory into `.agents/skills/overseas-drama-poster-design/`, keeping its references and scripts. See the [official skill documentation](https://developers.openai.com/codex/skills/).

## Start with a real brief

```text
Use $overseas-drama-poster-design.
Read the script and assets in this project.
Create two 3:4 portrait posters with the complete English title,
and one 4:3 landscape poster with no text anywhere.
Portrait and landscape may use different visual concepts.
Build the image around the protagonist's active choice.
Explore engraved or gilded lettering where it supports the concept.
Keep rendering clean and low-noise, with natural skin and fabric detail.
```

Provide the script or an approved synopsis, exact title, reference identities and periods, quantity, aspect ratios and allowed text. Existing project information is reused.

## What it does

- Finds a visual hook in the characters' relationships and circumstances.
- Compares written concepts before spending image generations on redundant ideas.
- Keeps the protagonist central through action, gaze, scale and space.
- Designs portrait and landscape independently when the brief allows it.
- Establishes title structure before choosing engraving, gilding, relief or other materials.
- Defaults to low-noise rendering without waxy skin or erased detail.
- Separates factual errors, concept failures and local refinements during review.
- Archives selected images, actual prompts and edit history.

The process is **story → visual proposition → concept selection → composition and lettering → image generation → visual review → delivery**. There is no fixed poster count, layout menu or palette.

## Requirements and scope

The workflow has been used with **Codex with image generation, editing and local file access**. Installing instructions does not supply an image model, account access or generation credits.

The included Python 3.10+ helper uses only the standard library. It checks image dimensions and exact aspect ratios, copies PNG/JPEG files unchanged, and builds a local gallery and ZIP. It does not generate, retouch, denoise, run OCR or judge aesthetics.

Other agents can read the design notes; their complete generation workflows have not been validated here.

## Targeted edits

```text
Use $overseas-drama-poster-design.
Refine only the title in the attached poster.
Keep the exact wording, people, expressions, hands, wardrobe,
scene, light and aspect ratio. Improve line breaks and letterforms,
using restrained copperplate engraving.
```

```text
Use $overseas-drama-poster-design.
Reduce coarse grain and chroma blotches in the face and dark suit.
Retain pores, hair, fabric detail and the intentional engraving inside
the title. Keep the rest of the image unchanged.
```

## Inside

The [skill entry point](skills/overseas-drama-poster-design/SKILL.md) routes to focused notes on concept selection, composition, lighting, typography, low-noise surfaces, reference analysis and delivery.

For packaging, follow the [manifest format](skills/overseas-drama-poster-design/references/prompt-patterns.md#文件清单与打包), then run:

```bash
python skills/overseas-drama-poster-design/scripts/package_posters.py manifest.json --output-dir delivery-v01
```

Visual review remains necessary after metadata checks pass.

## References and limitations

This public edition contains original workflow instructions, analytical notes and the helper. Third-party reference images are not redistributed. Attributed works retain source links; historical references with unconfirmed provenance remain text-only. The cover is an original workflow illustration, not a generated poster sample. See [third-party notices](THIRD_PARTY_NOTICES.md).

The workflow was refined through actual poster production. No independent multi-model, multi-genre benchmark or measured success-rate claim is provided. Check identities, title spelling, contact, occlusion and image quality on every selected output.

## Contribute

Open an [issue](https://github.com/XiaoWuheng/overseas-drama-poster-design/issues) with the intended behavior, actual result, environment and a minimal reproducible example. Remove private or unauthorized material before sharing. Prefer transferable decision rules over a growing collection of fixed recipes.

README organization was informed by [Baoyu's Skills](https://github.com/JimLiu/baoyu-skills) and [Superpowers](https://github.com/obra/superpowers); this project's text and workflow were written independently.

Original instructions, analysis, code and the diagram are under [MIT](LICENSE). Linked artwork, third-party fonts, scripts and assets retain their own rights.
