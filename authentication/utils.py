import string

import random

def generate_password() :

    password = ''.join(random.choices(string.ascii_letters+string.digits,k=8))

    return password