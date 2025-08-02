# Shubham Tiwari
def encrypt(plaintext,n):
    ans = ""
    for i in range(len(plaintext)):
        ch = plaintext[i]
        ans += chr((ord(ch) + n-65) % 26 + 65)
        n = n+1
    return ans

n = 2
plaintext = input("Enter a string: ")
plaintext = plaintext.upper()
print("Cipher Text is : " + encrypt(plaintext,n))
