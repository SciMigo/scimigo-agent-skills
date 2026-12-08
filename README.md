# SciMigo Agent Skills

Create teaching slides and mathematical animations with an agent you already use. These skills provide workflows; they do not require a SciMigo account or connector. Your agent, rendering tools, or optional voice provider may have their own costs.

## Skills

| Skill | Result |
| --- | --- |
| [`scimigo-free-slides`](skills/scimigo-free-slides/SKILL.md) | An editable presentation when the agent has PowerPoint tools, or an honestly labeled HTML/PDF deck. |
| [`scimigo-manim`](skills/scimigo-manim/SKILL.md) | A Manim scene and rendered animation. Narration is optional and timed to the scene when requested. |

Install a skill by copying its entire folder into your agent's skill directory. Start a new agent session, ask for the skill by name, and give it a topic or source material. See your agent's documentation for its skill directory and permissions. The skills contain no API keys or bundled renderers.

For a first check, ask `scimigo-free-slides` for five slides explaining binary search with a worked example. Ask `scimigo-manim` for a short silent animation showing why the area of a circle grows with its radius. Check the result's mathematical claims, readability, file format, and rendering before sharing it.

## What you need

- Slides: an agent that can write files, plus a presentation library or a browser/PDF renderer for the format you choose.
- Animation: [Manim Community](https://docs.manim.community/) and its rendering dependencies. For synchronized narration, use [Manim Voiceover](https://voiceover.manim.community/) with a recording or a voice service the user approves. See the skill's [voiceover reference](skills/scimigo-manim/references/voiceover.md) for the tested version pair, caching flag, and service requirements.

The skills describe how to make and check an artifact. They do not include a hosted generation service, payment flow, publishing integration, or access to private course material.

## License

The original files in this repository are MIT licensed. Manim and Manim Voiceover are separate projects with their own licenses and installation requirements. Do not copy media or source material into a public result unless you have the right to use it.
