# 余影 · Shadows Left Behind

An interactive digital shadow-puppet experience about NASA's Opportunity Mars rover (2004–2018). Step up to the screen and become the puppeteer: move your hand in front of the camera (or use the mouse) to guide the rover's shadow through its story.

**Play in the browser:** https://ja638amne.github.io/shadows-left-behind/

## Features
- Hand-gesture control via the camera (MediaPipe Hand Landmarker, runs fully on-device), with a mouse fallback
- Bilingual: 中文 / English, with voice narration in both languages
- Real NASA/JPL photographs from the Opportunity mission

## Run locally
- **In a browser:** serve the folder with any static server (e.g. `python -m http.server`) and open `http://localhost:8000`. The camera requires `localhost` or HTTPS.
- **Windows offline package:** download the ZIP from [Releases](../../releases), extract it, and double-click `START.bat`. It bundles its own Python runtime, so nothing needs to be installed.

## Credits
- Mission photos: NASA/JPL-Caltech
- Hand tracking: Google MediaPipe (see `vendor/LICENSE`)
