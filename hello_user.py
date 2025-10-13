def say_hello(user):
    return (f"Hello {user}")

def count_letter_of_name(user):
    return len(user)

print(say_hello('Giovanni'))
print(f"Lenght of name: {count_letter_of_name('Giovanni')}")