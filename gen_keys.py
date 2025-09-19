from Crypto.PublicKey import RSA


key = RSA.generate(2048)
private_key = key.export_key()

with open("private.pem", "wb") as f:
    f.write(private_key )

with open("public.pem", "wb") as f:
    f.write(key.publickey().export_key())