"""Generate a QR code that points to the live r1-app URL.

Run:  python make_qr.py
Outputs qr.png (scan it with the Rabbit R1 camera).
"""
import qrcode

URL = "https://solanofranco69-arch.github.io/r1-app/"

qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=12,
    border=4,
)
qr.add_data(URL)
qr.make(fit=True)

# Save a crisp PNG for printing/sharing.
img = qr.make_image(fill_color="black", back_color="white")
img.save("qr.png")
print("Saved qr.png ->", URL)

# Also print an ASCII version so it shows right in the terminal.
qr.print_ascii(invert=True)
