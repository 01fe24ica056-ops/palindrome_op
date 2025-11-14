# Palindrome Check Program

def is_palindrome(word):
    return word == word[::-1]

def main():
    word = input("Enter a string: ").strip()

    # Check length > 3
    if len(word) <= 3:
        print("Error: Word must be more than 3 letters!")
        return

    # Check palindrome
    if is_palindrome(word):
        print(f"'{word}' is a palindrome.")
    else:
        print(f"'{word}' is not a palindrome.")

if __name__ == "__main__":
    main()