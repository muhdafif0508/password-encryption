import hashlib

def crack_sha1_hash(hash, use_salts=False):
    # Load wordlist (10000 common passwords)
    with open("top-10000-password.txt", "r") as f:
        passwords = f.read().splitlines()

    salts = []
    if use_salts:
        with open("known-salt.txt", "r") as f:
            salts = f.read().splitlines()

    # Without salts
    if not use_salts:
        for pwd in passwords:
            if hashlib.sha1(pwd.encode()).hexdigest() == hash:
                return pwd
    else:
        # With salts
        for pwd in passwords:
            for salt in salts:
                # salt + pwd
                if hashlib.sha1((salt + pwd).encode()).hexdigest() == hash:
                    return pwd
                # pwd + salt
                if hashlib.sha1((pwd + salt).encode()).hexdigest() == hash:
                    return pwd

    # Not found
    return "PASSWORD NOT IN DATABASE"