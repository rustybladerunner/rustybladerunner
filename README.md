<!--
  Profile README for github.com/rustybladerunner
  Private work stays unnamed and intentionally nonspecific.
-->

# Systems, 3D tooling & local AI infrastructure

I build native GPU/3D tools, local AI workflows, desktop utilities, and interactive worlds—currently writing native graphics & physics tooling in **Blood**, **Rust**, **C++**, and **TypeScript**. Background in public safety and defense technology.

<img src="assets/terminal-bio.svg?v=2026-12-26" width="100%" alt="Terminal: rustybladerunner — Blood, Rust, C++, TypeScript, Python, Vulkan, UE5; most work is not on GitHub; impossibletask.dev" />

## Featured · Blood Bay

<a href="https://github.com/rustybladerunner/blood-bay"><img src="assets/blood-bay-hero.png" width="100%" alt="Blood Bay — native Vulkan 4x MSAA 3D model, animation, and physics review bay written in Blood running at 5.4 ms per frame with studio lighting presets, Reference PiP, 3D surface defect pinning, and structured agent feedback export." /></a>

**[Blood Bay](https://github.com/rustybladerunner/blood-bay)** (`MIT` · **Blood / Vulkan / `bgpu` / `bbox3d` / `BloodHeroUI`**) — A native, GPU-accelerated 3D model, animation, and physics review bay built for AI-agent 3D workflows. Born from months of dogfooding our own web Three.js and native Rust review bays, now rewritten into pure Blood: live folder watch + hot-reload (`.glb` / `.obj` / `bbox3d` sims), 5 studio lighting presets, PBR / Wireframe / Normals / Bounds, live Reference PiP, and 3D surface defect pinning that writes `.blood-bay/feedback.json` + snapshot straight back to Claude Code, Cursor, Codex, or Antigravity.

## Active open-source projects

| Project | Stack | What it does |
| :--- | :--- | :--- |
| **[blood-bay](https://github.com/rustybladerunner/blood-bay)** | Blood · Vulkan · `bgpu` · `bbox3d` | Native 60 FPS 3D/anim/sim review bay with 3D surface defect pinning and one-click structured feedback for coding agents (`MIT`). |
| **[obs-director-mcp](https://github.com/rustybladerunner/obs-director-mcp)** | Python · MCP · FFmpeg | Local OBS Studio automation over MCP with ordered production cues, smooth click-zoom post-processing, and per-step verified recordings (`MIT`). |
| **[impossible-task-skills](https://github.com/rustybladerunner/impossible-task-skills)** | Markdown · JS | Reusable engineering procedures for coding agents in full and condensed editions with measured trigger telemetry ([site](https://impossibletask.dev/skills/)). |
| **[field-notes-academy-samples](https://github.com/rustybladerunner/field-notes-academy-samples)** | Python | Short technical lessons built around real engineering decisions and reproducible calculations ([sample lesson](https://github.com/rustybladerunner/field-notes-academy-samples#can-you-rank-two-alerting-systems)). |
| **[Oligarchy](https://github.com/rustybladerunner/Oligarchy)** | TypeScript · QEMU | Automated QEMU harness for testing Omarchy releases and recording guest sessions and outcomes. |

<details>
<summary>Experiments & archive</summary>

Earlier research prototypes, standalone browser demos, and archived agent studies.

| Project | What it is |
| :--- | :--- |
| [alphalight](https://github.com/rustybladerunner/alphalight) | Static browser light experiment with adjustable warmth and requested 10 Hz / 40 Hz playback (flashing-light warning applies). |
| [signaled-gear](https://github.com/rustybladerunner/signaled-gear) | Engineering notes distilled from public talks and guides on agentic coding. |
| [Integrated-API-Bridge](https://github.com/rustybladerunner/Integrated-API-Bridge) | Standalone REST (Flask) and SOAP (Spyne) examples serving synthetic camera events. |
| [aldertrace](https://github.com/rustybladerunner/aldertrace) | Reproducible synthetic study of prerequisite routing for coding agents (documented negative result: routing overhead exceeded reading saved). |
| [jev-skills](https://github.com/rustybladerunner/jev-skills) | Integration review workflows and bounded evaluation examples for decision models. |
| [vigilant-cogwheel](https://github.com/rustybladerunner/vigilant-cogwheel) | Experimental local LoRA pipeline scaffold for Ministral-3B with dataset checks and contract tests. |

</details>

<details>
<summary>Tools & stack</summary>

<table>
<tr>
<td align="center" valign="top">

<strong>Languages</strong><br><br>
<img src="https://img.shields.io/badge/Blood-dc1f3a?style=flat&logoColor=white" alt="Blood" title="Blood" /><br>
<img src="assets/icons/rust.svg" height="28" alt="Rust" title="Rust" /><br>
<img src="assets/icons/cplusplus.svg" height="28" alt="C++" title="C++" /><br>
<img src="assets/icons/typescript.svg" height="28" alt="TypeScript" title="TypeScript" /><br>
<img src="assets/icons/python.svg" height="28" alt="Python" title="Python" /><br>
<img src="assets/icons/javascript.svg" height="28" alt="JavaScript" title="JavaScript" /><br>
<img src="assets/icons/gnubash.svg" height="28" alt="Bash" title="Bash" /><br>
<img src="assets/icons/powershell.svg" height="28" alt="PowerShell" title="PowerShell" />

</td>
<td align="center" valign="top">

<strong>3D & Graphics</strong><br><br>
<img src="https://img.shields.io/badge/Vulkan-AC162C?style=flat&logo=vulkan&logoColor=white" alt="Vulkan" title="Vulkan" /><br>
<img src="https://img.shields.io/badge/bgpu%20%2F%20bbox3d-dc1f3a?style=flat&logoColor=white" alt="bgpu / bbox3d" title="bgpu / bbox3d" /><br>
<img src="assets/icons/unrealengine.svg" height="28" alt="Unreal Engine" title="Unreal Engine" /><br>
<img src="assets/icons/blender.svg" height="28" alt="Blender" title="Blender" /><br>
<img src="assets/icons/threedotjs.svg" height="28" alt="Three.js" title="Three.js" /><br>
<img src="https://img.shields.io/badge/FFmpeg-007808?style=flat&logo=ffmpeg&logoColor=white" alt="FFmpeg" title="FFmpeg" />

</td>
<td align="center" valign="top">

<strong>Local AI & Agents</strong><br><br>
<img src="assets/icons/ollama.svg" height="28" alt="Ollama" title="Ollama" /><br>
<img src="https://img.shields.io/badge/ComfyUI-1C1C1C?style=flat&logoColor=white" alt="ComfyUI" title="ComfyUI" /><br>
<img src="https://img.shields.io/badge/MCP-6D28D9?style=flat&logoColor=white" alt="MCP" title="MCP" /><br>
<img src="https://img.shields.io/badge/FastMCP-0F172A?style=flat&logoColor=white" alt="FastMCP" title="FastMCP" /><br>
<img src="https://img.shields.io/badge/Pydantic-E92063?style=flat&logo=pydantic&logoColor=white" alt="Pydantic" title="Pydantic" />

</td>
<td align="center" valign="top">

<strong>Apps & Web</strong><br><br>
<img src="assets/icons/react.svg" height="28" alt="React" title="React" /><br>
<img src="assets/icons/svelte.svg" height="28" alt="Svelte" title="Svelte" /><br>
<img src="assets/icons/vite.svg" height="28" alt="Vite" title="Vite" /><br>
<img src="assets/icons/tauri.svg" height="28" alt="Tauri" title="Tauri" /><br>
<img src="assets/icons/maplibre.svg" height="28" alt="MapLibre" title="MapLibre" />

</td>
<td align="center" valign="top">

<strong>Infra & Networks</strong><br><br>
<img src="assets/icons/linux.svg" height="28" alt="Linux" title="Linux" /><br>
<img src="assets/icons/docker.svg" height="28" alt="Docker" title="Docker" /><br>
<img src="assets/icons/postgresql.svg" height="28" alt="PostgreSQL" title="PostgreSQL" /><br>
<img src="assets/icons/sqlite.svg" height="28" alt="SQLite" title="SQLite" /><br>
<img src="assets/icons/cloudflare.svg" height="28" alt="Cloudflare" title="Cloudflare" /><br>
<img src="assets/icons/cisco.svg" height="28" alt="Cisco" title="Cisco" /><br>
<img src="assets/icons/proxmox.svg" height="28" alt="Proxmox" title="Proxmox" />

</td>
</tr>
</table>

</details>
