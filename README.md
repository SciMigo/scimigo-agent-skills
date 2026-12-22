# SciMigo Agent Skills

Make slides, graphics, course plans and video drafts with the agent you already use. These are portable instructions. They use your agent and available local tools. Local creation needs no SciMigo account, but your agent or provider may charge for its own usage.

## Install in one project

Review the folders below before installing. From your project root, use a recent [GitHub CLI](https://cli.github.com/manual/gh_skill_install) with the preview `gh skill` command.

```sh
gh skill install SciMigo/scimigo-agent-skills --all --dir .agents/skills
```

Alternatively, download this repository and copy the individual folders you want from `skills/` into `.agents/skills/`. Keep each entire folder, including references and scripts. Preserve existing customizations if a name conflicts. Reopen your agent in that project.

- [Codex](https://developers.openai.com/codex/skills/) and [Grok Build](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/08-skills.md) both discover this project directory. In Codex, try `$scimigo-html-slides Make three offline slides about pollination.` In Grok Build, try `/scimigo-marketing-video Write a 15-second notebook launch storyboard. No render.`
- In Claude Code, use `.claude/skills/` as the destination. For other agents with SKILL.md support, follow their project directory conventions.
- Grok Bot is a separate client. Its remote MCP connection does not install local skills. See the account section below.

## Pick a workflow

| Skill | Example request |
| --- | --- |
| [scimigo](skills/scimigo/SKILL.md) | Help me choose a format for an investor demo. |
| [scimigo-infographic](skills/scimigo-infographic/SKILL.md) | Make a square SVG checklist from these three tips and my logo. |
| [scimigo-marketing-video](skills/scimigo-marketing-video/SKILL.md) | Write a product demo with timed shots, captions and a call to action. |
| [scimigo-powerpoint](skills/scimigo-powerpoint/SKILL.md) | Restyle my editable PPTX without losing notes. |
| [scimigo-html-slides](skills/scimigo-html-slides/SKILL.md) | Turn this brief into a self-contained browser presentation. |
| [scimigo-courseware](skills/scimigo-courseware/SKILL.md) | Map this textbook to eight classes and draft slides for chapter two only. |
| [scimigo-lecture-video](skills/scimigo-lecture-video/SKILL.md) | Turn my deck into timed narration and captions. |
| [scimigo-free-slides](skills/scimigo-free-slides/SKILL.md) | Explain binary search in five teaching slides with a worked example. |
| [scimigo-manim](skills/scimigo-manim/SKILL.md) | Animate how the area of a circle changes with its radius. |

## Local tools and Studio

HTML and SVG need file-writing tools and a browser for preview. Editable PowerPoint needs a presentation tool. Video needs a renderer and audio for narration. For math animation, install [Manim Community](https://docs.manim.community/). Optional [Manim Voiceover](https://voiceover.manim.community/) setup is covered in the [voiceover guide](skills/scimigo-manim/references/voiceover.md).

If a dependency is missing, ask for editable source or a brief you can paste into [Studio](https://scimigo.com/en/studio). Review the file list, upload only material you may share and approve the actual price in Studio. Installing skills grants no upload, payment or publishing permission.

## Optional account connection

For a remote MCP client with OAuth support, such as Grok Bot, add `https://api.scimigo.com/mcp` as a custom server. Review permissions in the browser and sign in with SciMigo. Try asking for your available credits using `get_account`. The current connector provides account information only. Do not paste passwords, access tokens or API keys into prompts.

## License

Original files are MIT licensed. Third-party tools and assets have their own licenses. Use only materials you have permission to share.
