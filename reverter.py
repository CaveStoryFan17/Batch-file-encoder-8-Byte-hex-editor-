file_path = input("Enter file path: ")

with open(file_path, "rb") as f:
    raw = f.read()

# Decode as UTF-8 (what the editor saved it as), then pack the characters back into raw UTF-16LE bytes

text = raw.decode("utf-8", errors="ignore")
recovered = text.encode("utf-16le", errors="ignore")

with open(file_path, "wb") as f:
    f.write(recovered)

print("Converted back to ASCII!")
input()
