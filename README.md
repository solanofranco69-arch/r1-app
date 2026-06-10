# r1-app

A tiny web app built for the **Rabbit R1** (240 × 282 px webview). Starter "hello world"
that proves the full pipeline: GitHub repo → GitHub Pages → QR code → R1.

## Live app

Once GitHub Pages is enabled, the app is served at:

```
https://solanofranco69-arch.github.io/r1-app/
```

## Get it on the R1 (install as a creation)

Scan **`qr.png`** with the Rabbit R1 camera to install it as a creation.

> **Important:** the R1 does *not* accept a QR that just encodes the bare URL — that scans as a
> "non-valid creation". A valid creation QR encodes a **JSON metadata object**. This matches
> rabbit's own QR tool ([creations-sdk → `qr/final/js/app.js`](https://github.com/rabbit-hmi-oss/creations-sdk)):
>
> ```json
> {
>   "title": "r1-app",
>   "url": "https://solanofranco69-arch.github.io/r1-app/",
>   "description": "A tiny hello-world creation built for the Rabbit R1.",
>   "iconUrl": "",
>   "themeColor": "#FE5000"
> }
> ```
>
> Regenerate the QR after changing any field with `python make_qr.py`.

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
