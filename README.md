<p align="center">
  <a href="https://shree-codezz.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" /><img alt="Sriram (Shree) — Developer, AI Builder, Photographer & Linux Tinkerer" src="./assets/banner-dark.svg" width="100%" /></picture></a>
</p>

<p align="center">
  <a href="https://shree-codezz.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/pill-portfolio-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/pill-portfolio-light.svg" /><img alt="Portfolio — shree-codezz.vercel.app" src="./assets/pill-portfolio-dark.svg" width="26.2%" /></picture></a>
  <a href="https://velora-ide.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/pill-velora-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/pill-velora-light.svg" /><img alt="Velora Cloud IDE" src="./assets/pill-velora-dark.svg" width="22.1%" /></picture></a>
  <a href="https://github.com/sriram-codezz/vela/releases/latest"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/pill-vela-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/pill-vela-light.svg" /><img alt="Vela Voice AI" src="./assets/pill-vela-dark.svg" width="19.8%" /></picture></a>
  <a href="https://www.linkedin.com/in/sriram-kumar-1178a7454"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/pill-linkedin-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/pill-linkedin-light.svg" /><img alt="LinkedIn" src="./assets/pill-linkedin-dark.svg" width="17.1%" /></picture></a>
  <a href="https://shree-codezz.vercel.app/assets/Sriram_Kumar_Resume.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/pill-resume-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/pill-resume-light.svg" /><img alt="Résumé PDF" src="./assets/pill-resume-dark.svg" width="12.8%" /></picture></a>
</p>

<br/>

### 01 · About Me

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./assets/about-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/about-light.svg" /><img alt="Hi, I'm Shree. I code, customize, and create." src="./assets/about-dark.svg" width="100%" /></picture>
</p>

<br/>

### 02 · Featured Builds

<p align="center">
  <a href="https://velora-ide.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/card-velora-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/card-velora-light.svg" /><img alt="Velora — AI-Powered Cloud IDE" src="./assets/card-velora-dark.svg" width="100%" /></picture></a>
</p>

<br/>

<p align="center"><a href="https://github.com/sriram-codezz/vela"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/card-vela-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/card-vela-light.svg" /><img alt="Vela — Offline English + Tanglish Voice Assistant" src="./assets/card-vela-dark.svg" width="47.8%" /></picture></a><img src="./assets/spacer.svg" width="3.0%" alt="" /><a href="https://github.com/sriram-codezz/VelFlow"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/card-velflow-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/card-velflow-light.svg" /><img alt="VelFlow — All-Web & VLC Optical Flow + HDR Suite" src="./assets/card-velflow-dark.svg" width="47.8%" /></picture></a></p>

<br/>

<details>
<summary><b>01 · Velora — Cloud IDE &amp; Compiler Architecture</b></summary>

- Runs **28 languages** inside warm `@vercel/sandbox` instances (hot pool + fast-path runner) with an interactive Linux PTY terminal and unbuffered C/C++ stdio
- Built-in **Gemini 2.5 Flash** Copilot (`Spot Errors`, `Explain`, `Fix Error`, `Assist`) via Vercel AI Gateway with a zero-key offline diagnostic engine
- Monaco Editor with IntelliSense &amp; inline ghost-text predictions, floating AI/Theme panel, streamlined Focus mode, **7 curated themes (4 animated cursors)**, and Touch EFX — [Live App ↗](https://velora-ide.vercel.app/) · [Source ↗](https://github.com/sriram-codezz/velora)

</details>

<details>
<summary><b>02 · Vela — Offline English + Tanglish Voice Assistant (v0.1.1)</b></summary>

- Dual-STT (**Whisper-base.en** + **IndicConformer** Tamil) running in parallel on **pure ONNX Runtime (zero PyTorch)** — ≤150 MB RAM &amp; ≤3% CPU idle on everyday laptops
- Decoupled background voice service (`vela-service`) + PySide6 **monochrome plasma orb UI** &amp; tray app with **Piper** English TTS
- **Owner Voiceprint Safety Gate** (`WeSpeaker` ONNX) verifying risky OS actions, zero cloud audio uploads, and one-click Windows `.exe` / Linux `.deb` installers — [Latest Release ↗](https://github.com/sriram-codezz/vela/releases/latest) · [Source ↗](https://github.com/sriram-codezz/vela)

</details>

<details>
<summary><b>03 · VelFlow — All-Web &amp; VLC Optical Flow + HDR Suite (v2.4.0)</b></summary>

- **All-Web Browser Extension (WebGL2):** live optical flow (`120/144 Hz` pacing, `1×1` scene-cut pass, 3-slot held-frame bridging), **HDR Glow**, per-site pause/resume toggle, YouTube bar buttons, and `1-Click` userscript install
- **VLC 3.0.x Native Plugin (C + Vulkan + Lua):** **60–240 fps** GPU motion interpolation with **`VK_NV_optical_flow` / `NvOFFRUC`** backends, **FidelityFX RCAS** adaptive sharpening, HDR10/HLG → SDR tone-mapping, and an in-app **Lua** control panel across Windows, macOS &amp; Linux — [Latest Release ↗](https://github.com/sriram-codezz/VelFlow/releases/latest) · [Source ↗](https://github.com/sriram-codezz/VelFlow)

</details>

<details>
<summary><b>04 · Interactive Portfolio — React 19, Three.js &amp; GSAP</b></summary>

- Built with **React 19**, **TypeScript**, **Vite 6**, **Tailwind CSS**, **Three.js**, **Framer Motion**, **GSAP**, and **Lenis** smooth scrolling — [Live Site ↗](https://shree-codezz.vercel.app/) · [Source ↗](https://github.com/sriram-codezz/portfolio)

</details>

<br/>

### 03 · Tech Stack

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./assets/tech-stack-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/tech-stack-light.svg" /><img alt="Tech Stack — Official Brand Icons" src="./assets/tech-stack-dark.svg" width="100%" /></picture>
</p>

<br/>

### 04 · Beyond Code

<p align="center">
  <a href="https://shree-codezz.vercel.app/#projects"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/beyond-code-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/beyond-code-light.svg" /><img alt="Beyond Code — Vertical Photography Showcase" src="./assets/beyond-code-dark.svg" width="100%" /></picture></a>
</p>

<br/>

### 05 · Stats &amp; Activity

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/stats-light.svg" /><img alt="Animated GitHub Stats & Codebase Mix" src="./assets/stats-dark.svg" width="100%" /></picture>
</p>

<br/>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./assets/snake-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/snake-light.svg" /><img alt="Animated 26-Week Contribution Snake" src="./assets/snake-dark.svg" width="100%" /></picture>
</p>

<br/>

---

<p align="center">
  <i>“I build the tools I wish existed — from 28-language cloud IDEs to 240 fps optical flow.”</i><br/>
  <sub>First-year B.Tech AI &amp; DS @ V.S.B. Engineering College · Ranked <b>#1 Overall on Code Galatta</b> · <a href="https://github.com/sriram-codezz">github.com/sriram-codezz</a> · <a href="mailto:shree.prof.oz@gmail.com">shree.prof.oz@gmail.com</a></sub>
</p>
