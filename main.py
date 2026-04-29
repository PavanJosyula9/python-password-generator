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
    if not isinstance(length, int):
        raise TypeError('Length must be a valid integer')
    
    if length <= 0:
        raise ValueError('Length must be greater than 0')
    
    pools: list[str] = []

    if use_lower:
        pools.append(string.ascii_lowercase)
    if use_upper:
        pools.append(string.ascii_uppercase)
    if use_digits:
        pools.append(string.digits)
    if use_symbols:
        pools.append(string.punctuation)

    if not pools:
        raise ValueError('At least one character set must be selected')
    
    if length < len(pools):
        raise ValueError('Length too short for selected character sets')
    
    password_chars: list[str] = [secrets.choice(pool) for pool in pools]

    combined_pool: str = ''.join(pools)

    remaining_length = length - len(password_chars)
    password_chars += [secrets.choice(combined_pool) for _ in range(remaining_length)]

    secrets.SystemRandom().shuffle(password_chars)

    password = ''.join(password_chars)
    return password
    
def main() -> None:
    try:
        password: str = generate_password()
    except (ValueError, TypeError) as e:
        print(e)
    else:
        print(f"Generated password: {password}")

if __name__ == '__main__':
    main()