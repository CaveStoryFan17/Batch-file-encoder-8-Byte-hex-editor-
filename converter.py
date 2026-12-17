print("Ënter file name or path")
print()

inpt = input()

file_path = inpt

# Edit these 8 bytes (in hex) to whatever you want, or keep them the same for the encoder:

b1 = "FF"
b2 = "FE"
b3 = "26"
b4 = "63"
b5 = "6C"
b6 = "73"
b7 = "0D"
b8 = "0A"

new_bytes = bytes.fromhex(b1 + b2 + b3 + b4 + b5 + b6 + b7 + b8)

with open(file_path, "r+b") as f:
    f.seek(0)
    f.write(new_bytes)

print("Updated the first 8 bytes!")

input()
