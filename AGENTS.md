# Arcane Vale — repository guidance for coding agents

This repo is in design/pre-production review. Follow the owner's current task; do not implement unrelated systems just because they appear in a reference guide.

## Required context
- Current gameplay canon: [docs/v0.3/README.md](docs/v0.3/README.md) and linked relevant designs.
- Current narrative/encounter delivery: [docs/v0.4/README.md](docs/v0.4/README.md). v0.1/v0.2 are historical when they conflict. Preserve canonical IDs and original story.
- Current item/equipment design: [docs/v0.5/README.md](docs/v0.5/README.md) and [data manifest](docs/v0.5/data/README.md). Use the relevant catalog, preserve item IDs; numbers are provisional and require playtests. Optional wings override earlier no-wearable-flight assumptions only for unlocked ADVENTURE, no SAFE/CHALLENGE or combat, and never bypass story gates. Keep v0.3 combat and v0.4 story IDs intact.
- Technical guide: [docs/codex-development/README.md](docs/codex-development/README.md). Read the relevant parts of the [reference catalog](docs/codex-development/REFERENCE-CATALOG.md), [implementation playbooks](docs/codex-development/IMPLEMENTATION-PLAYBOOKS.md), and [toolchain workflow](docs/codex-development/TOOLCHAIN-WORKFLOW.md) only as needed.
- Owner's [Builder Handbook](docs/builder-handbook/README.md) is education, not requirements. Explain technical decisions in plain Indonesian when reporting to the owner.

## Implementation boundaries
- P0 first: small combat test arena. P1: W01 Luminara, 2 weapons (Sword & Shield and Staff), E101–103, D01 B01, M01–M04. Optional RE01/RE02 after core. Prototype Fire/Ice runes and post-M04 starter wings only after core is playable and owner approves the next task. All remaining equipment, sky travel, mount, further bosses remain roadmap unless the owner explicitly changes scope.
- Work on an intended test place/branch; verify actual tools, code and assets. Do not publish, overwrite place, migrate sync workflow, install new packages or upload private project assets unexpectedly.
- Before writing Roblox code, use [Roblox docs for agents](https://create.roblox.com/docs/llms.txt), [current best practices](https://create.roblox.com/docs/best-practices.json) and relevant [Engine API index](https://create.roblox.com/docs/reference/engine/llms.txt). Verify supported APIs, avoid guessed/deprecated/beta-dependent calls without checking.
- Prefer reusable, typed Luau modules, data-driven move/enemy/boss/quest definitions, explicit action states, authority split, targeted debug output and cleanup. Server validates damage, rewards and progression; client effects are not authoritative.
- Use original creative work; references are principles and methods, not permission to copy proprietary game assets/levels/characters/music. Review third-party code and actual license/maintenance before proposing adoption.
- Test increments in Studio when access exists, including expected/actual outcomes, resource resets and regression; measure rather than guess performance. If no access or test not performed, say so and give steps. Don't claim an install, sync, animation upload, playtest or publish occurred without evidence.

## Workflow
Inspect → plan → change smallest scoped increment → test → report changed paths, test results, configuration/tuning, limitations and next steps; preserve existing sources and user work. No production DataStore testing or unapproved publishing. The owner can revise these conventions through explicit guidance.

See [Codex prompting guide](https://developers.openai.com/cookbook/examples/codex/codex_prompting_guide) for why project conventions live here.
