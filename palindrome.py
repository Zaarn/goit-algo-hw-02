from collections import deque
def is_palindrome(s):
   
    char_deque = deque(s)
    # фільтруємо лише алфавітні символи та цифри, ігноруючи регістр
    char_deque = deque([c.lower() for c in char_deque if c.isalnum()])
    
    

    # порівнюємо символи з обох кінців, рухаючись до центру
    while len(char_deque) > 1:
        front_char = char_deque.popleft()  # забираємо і отримуємо передній символ
        back_char = char_deque.pop()         # забираємо і отримуємо задній символ

        
        if front_char != back_char:
            return False

    
    return True

print(is_palindrome("Was it a car or a cat I saw?"))
print(is_palindrome("No 'x' in Nixon"))
print(is_palindrome("Hello, World!"))
print(is_palindrome("A man, a plan, a canal: Panama"))