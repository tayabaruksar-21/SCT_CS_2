from PIL import Image

def encrypt_image(image_path, key):
    img = Image.open(image_path)
    pixels = img.load()
    width, height = img.size

    for i in range(width):
        for j in range(height):
            r, g, b = pixels[i, j]
            pixels[i, j] = (r ^ key, g ^ key, b ^ key)

    img.save("encrypted_image.png")
    print("Image encrypted and saved as encrypted_image.png")

def decrypt_image(image_path, key):
    encrypt_image(image_path, key)
    import os
    os.rename("encrypted_image.png", "decrypted_image.png")
    print("Image decrypted and saved as decrypted_image.png")

def main():
    print("===== Image Encryption Tool =====")
    print("1. Encrypt Image")
    print("2. Decrypt Image")
    choice = input("Choose an option (1 or 2): ")
    
    image_path = input("Enter image file path: ")
    key = int(input("Enter key value (1-255): "))

    if choice == "1":
        encrypt_image(image_path, key)
    elif choice == "2":
        decrypt_image(image_path, key)
    else:
        print("Invalid choice!")

main()