import kagglehub

print("Starting download...")

path = kagglehub.dataset_download("olistbr/brazilian-ecommerce")

print("Downloaded to:")
print(path)