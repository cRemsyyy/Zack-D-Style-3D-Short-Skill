# Zack D Style 3D Short Skill

Free beginner skill for **Claude Code, OpenCode, Codex** and other coding agents.

It teaches a first-timer in Blender how to go from a red cube to a **2-second falling-phone MP4**, then how to turn a true story into a **30-60 second 3D Short**. Plain Hinglish if you write Hinglish.

**Made by [@nhremii on Instagram](https://www.instagram.com/nhremii/).**

![The path](docs/images/pipeline.png)

## Watch the style first

This is a real Zack D. Films Short — the kind of video this skill helps you learn to build. It is **not** our video and we are not affiliated with the channel.

[![How Stitches Work — Zack D. Films](https://i.ytimg.com/vi/ttuKeS5k4Uo/hqdefault.jpg)](https://www.youtube.com/shorts/ttuKeS5k4Uo)

**How Stitches Work** · 255M views · [watch on YouTube](https://www.youtube.com/shorts/ttuKeS5k4Uo)

More good examples: [How Spies Listen Through A Light Bulb](https://www.youtube.com/shorts/-ylPOVJJvws) · [Researchers Discovered Crows Can Count](https://youtube.com/shorts/fhB5a9iUpQY) · [channel](https://www.youtube.com/@zackdfilms)

![The style pattern](docs/images/style.png)

## What it uses

| Tool | Job in this skill |
|---|---|
| **Blender** | The main app. Boxes, phone, camera, keyframes, light, render |
| **MCP add-on** (`mcp-for-blender`) | Optional. Lets a chat app control local Blender. You review every action |
| **uv** | Installs the add-on on Windows (`winget install --id=astral-sh.uv -e`) |
| **Claude Desktop / Claude Code** | Where the skill lives and gives one step at a time |
| **Poly Haven / BlenderKit** | Optional free models and materials — you check the licence |
| **Mixamo / ActorCore** | Optional characters and motion — local import only |
| **Phone recorder or ElevenLabs** | Your voice. ElevenLabs only if you check plan, rights and credit cost |
| **Blender Video Editor + FFmpeg** | Cuts the shots, adds captions and voice, exports H.264 / AAC MP4 |

**What the real channel uses** (public job posts and a freelancer portfolio, not this skill): contract 3D artists, Blender, Cascadeur for falls, BlenderKit, After Effects for finishing, EmberGen for smoke/fire and Flamenco for rendering. See [STYLE STUDY](docs/STYLE-STUDY.md).

## How good is it — honestly

**Great for**
- Learning Blender without being thrown into a film set
- Exact numbers: metres, frames, camera height, light power
- Working with zero paid models, voices or sound packs
- Safety: never clears a scene, never touches private files, asks before spending

**Not for**
- One-click viral videos
- The semi-realistic Zack D look on day one — this starts with simple boxes
- Claiming the agent changed Blender: without the MCP connection, it only teaches. You do the clicks

**Verdict:** 9/10 as a first lesson, 6/10 as a fast Short workflow, 5/10 on final polish until you add better models and lighting. That is a fair starting point, not a toy.

## The first shot

![Phone scene](docs/images/phone-scene.png)

![Timing](docs/images/timing.png)

You build a red phone, two grey blocks and a shelf. Set **30 fps, frames 1-60**. Phone stays high to frame 33, falls to frame 45, and stops there through frame 60. One fixed camera, 1080 x 1920, orthographic, 65 W light. Silent is fine.

## Install

### Claude Code / OpenCode / Codex

```bash
git clone https://github.com/cRemsyyy/Zack-D-Style-3D-Short-Skill.git
mkdir -p ~/.claude/skills
cp -R Zack-D-Style-3D-Short-Skill/beginner-3d-short ~/.claude/skills/beginner-3d-short
```

- **OpenCode:** copy to `~/.config/opencode/skills/beginner-3d-short`
- **Codex / other agents:** copy to `.agents/skills/beginner-3d-short` and add a line to `AGENTS.md`

### Claude Desktop (upload)

Settings → Capabilities → enable **Create and edit files** or **Code execution and file creation** after reading the permissions. Then **Plugins → Add → Upload plugin** and pick this ZIP (older layout: **Customize → Skills → + → Create skill → Upload a skill**). Keep the skill enabled in **Your plugins**.

Installing the skill does **not** connect Blender. That is a separate step.

## Blender windows you need

![Blender UI](docs/images/blender-ui.png)

## Copy-paste prompts

> beginner-3d-short: connect check. I am on Windows with Blender [version]. Tell me what to click.

> beginner-3d-short: do the 2-second practice. Laal cube se phone banao. Pehle ek frame check karo, phir MP4.

> beginner-3d-short: ab ek alag file mein meri sachchi story ka 40-second Short banao. Pehle facts aur script check karo.

More in [docs/PROMPTS.md](docs/PROMPTS.md).

## The rules

- Two independent reports before any fact goes in the script. No invented quotes.
- Generic character. No private names, photos, voice clones or likenesses.
- Save to a **new** file. Never clear a scene or discard unsaved work.
- Ask before anything that costs money or credits. State the cost first.
- Check every asset licence. Keep a local credit list.
- Check the last frame, the voice and the credits on a phone before upload.

## Folder map

```text
beginner-3d-short/
├── SKILL.md                    # the skill
├── README_HINGLISH.md          # Hinglish learner guide
└── templates/
    ├── script_template.md      # facts, script, assets
    └── shot_list_template.md   # voice to frames
docs/images/                    # tutorial diagrams
```

## Fixes

See [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md).

## Credits

- **Skill, tutorial and packaging:** [@nhremii on Instagram](https://www.instagram.com/nhremii/)
- **Style reference:** [Zack D. Films](https://www.youtube.com/@zackdfilms) — studied as a genre, not copied. No affiliation.
- **Tools:** Blender, the community `mcp-for-blender` add-on, uv, Poly Haven, BlenderKit, Mixamo, ActorCore. Each keeps its own licence.
- **YouTube thumbnails:** served by YouTube from the linked public Shorts.
