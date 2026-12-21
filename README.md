# XQC Skills

![XQC Skills banner showing xQc shouting into a microphone at a startled little computer](docs/xqc-skills.png)

**Eleven XQC-inspired agent skills. Run a game studio entirely by yelling into a microphone.**

At 9:00 the CEO asked for a nicer jump. At 9:04 there were three physics departments. At 9:07 a heckler correctly identified that the floor was moving.

Welcome to management.

Based on [xQc's vibe coding sessions](https://www.youtube.com/playlist?list=PLDjvTChhIpl0). Built for coding agents that can read Markdown. Each skill works independently. The office renderer is optional.

## Your first shift

Open this repository in a coding agent and give it a file to read. No installation, startup script or global configuration required. For work on another project, point the agent to the skill file and specify the target project separately.

> Read skills/heckler-alert/SKILL.md and use it for this review. A heckler says two clicks on the dashboard will dispatch more agents. Check the renderer and show me the receipts. No edits.

For a second shift, try the same thing with the file for any department below. In a host with a skill picker, you can also use its native invocation syntax. Nothing here registers slash commands.

## Company directory

| Department | What it does | Try saying |
| --- | --- | --- |
| [Rage Prompt](skills/rage-prompt/SKILL.md) | Turns a rambling review into a precise brief, keeping corrections straight. | “Bonk two. Louder. Actually earlier. Same volume. Leave the shoes alone.” |
| [Half Playable](skills/half-playable/SKILL.md) | Cuts a giant idea down to a complete loop with a retry. | “Daily slop goal. Forklift roguelike. I have lunch in twenty minutes.” |
| [Swarm It](skills/swarm-it/SKILL.md) | Divides independent jobs or auditions competing takes. **Zerg it** adds a challenge round. | “Swarm it heavy. Three jumps, same level. Zerg the winner.” |
| [Fill the Cubicles](skills/fill-the-cubicles/SKILL.md) | Builds an offline office dashboard with evidence at each desk. | “Show me every studio and explain why audio is still cooking.” |
| [Heckler Alert](skills/heckler-alert/SKILL.md) | Checks outside advice against the project and rules on the claim. | “Chat says our collision bug is a DNS issue. Investigate.” |
| [Don't Overcook](skills/dont-overcook/SKILL.md) | Finds complexity you can remove without breaking behavior. | “Why does the garden fence have a plugin system?” |
| [You're Fired](skills/youre-fired/SKILL.md) | Compares a failing approach to a challenger and rehires the incumbent if it wins. | “Fire the camera team. If the new camera clips too, rehire them.” |
| [Impress Me](skills/impress-me/SKILL.md) | Builds one memorable, replayable surprise. | “The studio closes at five. Give me a reason to renew the lease.” |
| [Hallucinate](skills/hallucinate/SKILL.md) | Tries three odd creative directions in isolation. | “Every time I turn around the wallpaper changes. Make that the game.” |
| [Hill Climb Loop](skills/hill-climb-loop/SKILL.md) | Runs bounded trials against a baseline and keeps verified gains. | “Get below 16 ms. Drawing the player is mandatory.” |
| [Emergency Agent Meeting](skills/emergency-agent-meeting/SKILL.md) | Reconstructs the goal, finds conflicting work and identifies the next move. | “Nobody touch anything. Why do we have two backends for Pong?” |

## Tour the office

![Fictional office with four cubicles showing Physics verified, Audio cooking, Level design blocked and Management unknown](docs/office.png)

Run from the repository root with Python 3.9 or newer. The example is fictional. Select a desk to see the evidence behind its status.

```sh
python3 skills/fill-the-cubicles/scripts/office.py skills/fill-the-cubicles/example.json office.local.html
```

Open `office.local.html` locally. The renderer produces one standalone file and refuses to overwrite an existing one. Use a new filename for the next shift. No server, network requests or background process. Keep real status reports private.

## Management training footage

- [The CEO discovers swarming](https://www.youtube.com/watch?v=tYfRXRhD23I&t=1690s) and [places an order three minutes later](https://www.youtube.com/watch?v=tYfRXRhD23I&t=1904s).
- [A formal definition of Zerging](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=2151s) and [the heckler intake procedure](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=3625s).
- [Four bonks audition](https://www.youtube.com/watch?v=jNshDparTv8&t=6159s). Later, [an employee completes the entire firing and rehiring process in seconds](https://www.youtube.com/watch?v=jNshDparTv8&t=9486s).
- [Management requests actual cubicles](https://www.youtube.com/watch?v=7Jv1UwAP_TE&t=9147s).

The examples here are original jokes. No affiliation with or endorsement by xQc. The skills interpret “mega token burn” as enthusiasm. Your host's permissions and spending limits still apply. If agents are unavailable, comparisons can run serially. The office only knows what you give it.

## Quality control

Run `python3 -m unittest discover -s tests -v` for the directory and renderer checks. Use the [audition sheet](docs/auditions.md) to check an agent's behavior with each skill.
