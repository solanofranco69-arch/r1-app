"""Generate a QR code that installs r1-app as a Rabbit R1 *creation*.

A valid R1 creation QR does NOT encode a bare URL. The R1 expects a JSON
object with the creation's metadata (this matches rabbit's own QR tool in
github.com/rabbit-hmi-oss/creations-sdk -> qr/final/js/app.js):

    {"title", "url", "description", "iconUrl", "themeColor"}

Run:  python make_qr.py
Outputs qr.png -> scan it with the Rabbit R1 camera to install the creation.
"""
import json
import qrcode

# The creation metadata the R1 reads from the QR.
creation = {
    "title": "r1-app",
    "url": "https://solanofranco69-arch.github.io/r1-app/",
    "description": "A tiny hello-world creation built for the Rabbit R1.",
    "iconUrl": "",            # optional; leave empty or point to a hosted icon
    "themeColor": "#FE5000",  # rabbit orange (their tool's default)
}

# The QR payload is the raw JSON string (no URI scheme / prefix).
payload = json.dumps(creation)

qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=10,
    border=4,
)
qr.add_data(payload)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("qr.png")
print("Saved qr.png")
print("Encoded creation payload:")
print(payload)
