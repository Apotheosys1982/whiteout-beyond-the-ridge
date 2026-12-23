<p align="center"><sub>BARROS SPATIAL &nbsp; / &nbsp; FIRST-PERSON CAMPAIGN</sub></p>
<h1 align="center">WHITEOUT — Beyond the Ridge</h1>
<p align="center"><strong>The station is only the beginning.</strong></p>
<p align="center"><a href="https://barros-whiteout.netlify.app/"><img src="docs/badges/launch.svg" alt="Play in browser"></a> &nbsp; <a href="https://apotheosys1982.github.io/whiteout-beyond-the-ridge/watch.html"><img src="docs/badges/watch.svg" alt="Watch 51 seconds"></a> &nbsp; <a href="https://github.com/Apotheosys1982/whiteout-beyond-the-ridge/raw/refs/heads/main/docs/index.html"><img src="docs/badges/download.svg" alt="Download 7.65 MB"></a></p>

[![Kestrel Station in the snow](docs/cover.jpg)](https://barros-whiteout.netlify.app/)

Restore power in the research wing and find the hidden route through Kestrel Station. Beyond the storm shutters, a frozen valley separates you from the glacial reactor. Three optional field logs are tucked along the route.

<table><tr><td width="33%"><img src="docs/one.jpg" alt="Research wing"><br><sub>Research wing</sub></td><td width="33%"><img src="docs/two.jpg" alt="Alpine crossing"><br><sub>Alpine crossing</sub></td><td width="33%"><img src="docs/three.jpg" alt="Glacial reactor"><br><sub>Glacial reactor</sub></td></tr></table>

**Website update** · Share the live link for a scene preview or use Add to Home Screen to save its icon. To rebuild the Netlify edition, run `python3 build-site.py` with Python 3.10 or newer in a fresh checkout. Publish only `site-dist/`. The downloadable edition in `docs/` is unchanged.

## First steps

| | Controls |
|---|---|
| Desktop | Choose **Start mission**. Move with **W A S D**, look with the mouse, jump with **Space** and use **E** at prompts. **Esc** pauses. |
| Landscape touch | Drag on the left to move and on the right to look. Swipe up on the left to interact at a prompt or zoom elsewhere. Hold both thumbs still to pause. |
| Progress | Return in the same browser to resume a saved checkpoint when storage is available. Starting a new run clears the save. |

## Inside the build

The campaign combines puzzles, platform traversal and robotic encounters. Use a WebGL 2 browser with floating-point render targets. Desktop Chrome is the reference platform. Mobile testing used touch emulation.

**RenderForge V2** · WebGL 2 · Single-file HTML · [Walkthrough MP4](https://apotheosys1982.github.io/whiteout-beyond-the-ridge/walkthrough.mp4)

For offline use, [download the HTML file](https://github.com/Apotheosys1982/whiteout-beyond-the-ridge/raw/refs/heads/main/docs/index.html) and open it in desktop Chrome with hardware acceleration enabled. If GitHub shows a file preview, choose **Download raw file**. No local server or package installation is needed.

This showcase contains the playable build, in-engine captures and an edited walkthrough. [File checksums](SHA256SUMS) · [Third-party notices](THIRD-PARTY.txt) · [ShieldCN badges](docs/badges/sources.txt)

---

**More from BARROS Spatial** &nbsp; [Frontier Ground](https://github.com/Apotheosys1982/frontier-ground) · [Aether Observatory — Ascendant](https://github.com/Apotheosys1982/aether-observatory) · [Solace — Arroyo](https://github.com/Apotheosys1982/solace-arroyo)
