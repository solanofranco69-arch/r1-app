# r1-app

A tiny web app built for the **Rabbit R1** (240 × 282 px webview). Starter "hello world"
that proves the full pipeline: GitHub repo → GitHub Pages → QR code → R1.

## Live app

Once GitHub Pages is enabled, the app is served at:

```
https://solanofranco69-arch.github.io/r1-app/
```

## Get it on the R1

Scan **`qr.png`** (in this repo / generated locally) with the Rabbit R1 camera, or open the URL
above in the R1 browser.

## Develop

It's a static site — no build step. Open `index.html` in any browser, or serve the folder:

```bash
python -m http.server 8000
# then visit http://localhost:8000
```

## Files

- `index.html` — markup, viewport locked to the R1 screen
- `style.css` — R1-sized dark/orange theme
- `script.js` — live clock (proves JS runs on device)
