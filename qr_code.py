import qrcode
data = "https://github.com/byte-49"

qr = qrcode.make(data)

qr.save("qrcode.png")

print(" QR code generted successfully!")