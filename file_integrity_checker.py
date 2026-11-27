import hashlib

data = input("Enter sample text: ")

result = hashlib.sha256(data.encode())

print("SHA256 Hash:")
print(result.hexdigest())