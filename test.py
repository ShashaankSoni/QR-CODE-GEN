import qrcode
url=input("Enter the url to convert into QRCODE: ").strip()
filename=input("Enter the name of file u want to save the qrcode as with the extension: ").strip()
qr=qrcode.QRCode(box_size=10, border=4)
qr.add_data(url)
image=qr.make_image(fill_color="black",back_color="white")
image.save(filename)
print(f"the QR code is saved as {filename}")