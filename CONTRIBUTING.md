# Contributing

[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](CONTRIBUTING.md)
[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](zh/CONTRIBUTING.md)
[![HOME](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](README.md)

Pages are generated. Edit the files in `data/`, not the Markdown pages.

1. Edit or add a file in `data/projects/` or `data/compat/`. For a new maintainer, also add an entry to `data/maintainers.json`.
2. Run `python3 scripts/build.py`.
3. Open a pull request with the data and the generated pages.

Your commits will be public, including the email address in them. GitHub can hide it: turn on "Keep my email addresses private" in your email settings and use the noreply address it gives you.

Contributions are accepted under this repository's [MIT licence](LICENSE). We do not take over any copyright you hold. By submitting, you confirm that you wrote the contribution or otherwise have the right to submit it under that licence, including where an employer or an AI tool was involved. Write in your own words; do not paste text, photos or logos from the projects.

English is the default language of this repository. English pages sit at the root and Chinese pages under `zh/`. Issues and pull requests are welcome in either language.

## Opening an issue

Use one of the three forms: correction, project suggestion, or idea or question.

- Search first, and keep each issue to one project or topic.
- For a correction, name the page, say what is wrong and link an official source.
- For a suggestion, link the public repository and its licences. Meeting the rules below does not guarantee a listing.
- If you work on the project, or on a competing one, say so. You are welcome to post either way.
- If you used an AI tool to write the issue, open and check every link yourself first.
- Discuss the content, not the people. No advertising, harassment or disputes between projects. See the [code of conduct](CODE_OF_CONDUCT.md).
- For help with a listed project, or to report a security problem in it, contact that project directly. For a security problem in this repository, see [SECURITY.md](SECURITY.md).
- Issues are public. Do not post personal data, credentials, or confidential or leaked material. We may edit or remove posts that contain them.

We aim to check claims against their sources and normally say why an issue is closed. Issues without a usable source may be closed; you can add one later and ask to reopen. We may close or remove posts that break these rules.

## Rules for listings

- A project must publish at least one of these: code, weights, data or hardware designs. Closed products are not listed as projects; they may appear as robots in the compatibility tables.
- Individuals and companies follow the same standard. The embodied part must be central to the project or work on its own, with code that runs or a design that can be built.
- Link every licence and compatibility claim to an official source: repository, documentation or model page.
- Pin GitHub and Hugging Face links to a commit. Read the LICENSE file and the README; do not rely on the label a platform detects.
- If sources disagree, say so. Mark the licence unclear unless a more authoritative source settles it or every version leads to the same answer.
- Use media reports only when no official source exists, and name them as such.
- Write both English and Chinese in the data files.
- If you find nothing, say so. Do not guess.
- Keep descriptions factual: no praise, rankings or marketing claims.
- No prices.
- Do not include personal data, credentials, internal documents or leaked material.
- If you work on the project you suggest, please say so.

## Rules for compatibility tables

- One table covers one robot, or close versions of it. A robot is added when official sources say enough about it, never because a maker asks or pays.
- Checkpoint available: weights trained on real or simulated data from this robot or its series are public, and official docs or scripts name these weights and show how to run them. Community weights that no official source names do not count.
- Needs training or fine-tuning: official documentation shows how, but you train or fine-tune first.
- Third-party: a port from neither the model's authors nor the framework's official code.
- Nothing found: the linked source does not show support. It does not mean the model cannot work.
- Simulation: the simulation platform, its official model library or its official examples include this robot or a close version, or the robot's developer provides the models or tasks for it. If official docs show how to run a model there, say so in the note.
- List models with nothing found as well. In every note, say what is missing or limited, such as a non-commercial licence or a single tested task.
