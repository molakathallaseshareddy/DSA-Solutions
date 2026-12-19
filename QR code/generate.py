
import qrcode

# Bank website URL
website_url = "https://google.com/"

# Create QR code
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=15,
    border=4
)

# Add website URL
qr.add_data(website_url)
qr.make(fit=True)

# Generate QR image
qr_image = qr.make_image(
    fill_color="black",
    back_color="white"
)

# Save QR code
qr_image.save("DCCB_QR.png")

# dubugging print statements
print("QR Code generated successfully!")
print("File: Kurnool_DCCB_QR.png")
