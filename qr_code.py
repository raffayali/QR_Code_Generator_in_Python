import qrcode as qr
img= qr.make("https://github.com/raffayali")
img.save("My GitHub.png")