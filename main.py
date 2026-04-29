import secrets
import string

def generate_password(length = 12, 
                      use_lower = True, 
                      use_upper = True,
                      use_digits = True,
                      use_symbols = True
                      ) -> str:
    '''
    Generate a secure random password based on selected rules. 

    Args:
        length (int): Length of the password
        use_lower (bool): Include lowercase letters
        use_upper (bool): Include uppercase letters
        use_digits (bool): Include digits
        use_symbols (bool): Include symbols

    Returns:
        str: Generated password
    '''
    if length <= 0:
        raise ValueError('Length must be greater than 0')
    
    char_pool: str = ''

    if use_lower:
        char_pool += string.ascii_lowercase
    if use_upper:
        char_pool += string.ascii_uppercase
    if use_digits:
        char_pool += string.digits
    if use_symbols:
        char_pool += string.punctuation

    if not char_pool:
        raise ValueError('At least one character set must be selected')
    
    password: str = ''.join(secrets.choice(char_pool) for _ in range(length))
    return password
    
def main() -> None:
    try:
        password: str = generate_password()
    except ValueError as e:
        print(e)
    else:
        print(f"Generated password: {password}")

if __name__ == '__main__':
    main()