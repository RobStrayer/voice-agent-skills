# Third-party notices

Upstream files remain under their original licenses and copyright notices. The root MIT license applies to original Voice Agent Skills material. Linked projects are not redistributed by this repository.

| Source | Copied material | License files |
| --- | --- | --- |
| [elevenlabs/skills](https://github.com/elevenlabs/skills/tree/19f67eb4da5a6f66466f2f57baf01909d137241f) | `skills/elevenlabs/`, 8 skills | [MIT](licenses/elevenlabs/LICENSE) |
| [livekit/agent-skills](https://github.com/livekit/agent-skills/tree/bebe6dd9a07427726b2d006768356f85f3d2690c) | `skills/livekit/`, 10 skills | [MIT](licenses/livekit/LICENSE) |
| [pipecat-ai/skills](https://github.com/pipecat-ai/skills/tree/cca35d3b85665fb417fddb2bc8ec8a5c3805aa57) | `skills/pipecat/`, 3 skills | [BSD-2-Clause](licenses/pipecat/LICENSE) |
| [cartesia-ai/skills](https://github.com/cartesia-ai/skills/tree/fc04c7946e0f113d4a41b5395ea6ce7405846be4) | `skills/cartesia/`, 12 skills | [MIT](licenses/cartesia/LICENSE) |
| [twilio/ai](https://github.com/twilio/ai/tree/3f16737b0ed86830773655a4889748bc4994f17f) | `skills/twilio/`, 6 skills | [MIT](licenses/twilio/LICENSE) |
| [openai/skills](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431) | `skills/openai/`, 2 skills | [speech LICENSE.txt](skills/openai/speech/LICENSE.txt), [transcribe LICENSE.txt](skills/openai/transcribe/LICENSE.txt) |

Each copied skill folder holds the files listed for it in sources.json, which at the recorded commit were the complete upstream folder with its supporting references, metadata, assets, and scripts. scripts/verify.py rejects any file in a copied folder that sources.json does not list. The weekly upstream check compares the tracked paths and SKILL.md files, so a new file added upstream inside an existing skill is found only when a refresh is reviewed by hand. Group license files are copied without modification. OpenAI skills include their own Apache-2.0 license files. No license is inferred from a different SDK, provider brand, or general repository popularity.

The exact upstream path, pinned commit, copied path, and SHA256 for each of the 121 copied files are recorded in [sources.json](sources.json). Vendored file content is unchanged from the recorded source. Any future changes must be recorded as patches.

The website's headings are set in [Bricolage Grotesque](https://github.com/ateliertriay/bricolage), copyright 2022 The Bricolage Grotesque Project Authors, under the [SIL Open Font License 1.1](site/static/fonts/OFL.txt). The font file in `site/static/fonts/` is the Latin subset from the `@fontsource-variable/bricolage-grotesque` 5.3.1 package, unchanged. It is served with the website only and is not part of any skill.

**Copying one skill folder.** Most license files live under [licenses/](licenses/), not inside each skill folder. If you copy a single provider skill out of this repo, copy its provider's license file with it, and keep links to sibling skills or replace them with links to the pinned upstream commit above.

Model weights, recordings, datasets, and hosted services are not included. Their terms can differ from the licenses of linked libraries and example code.
