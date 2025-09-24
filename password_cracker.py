import hashlib


def obtener_password():
    password_con_salt={}
    password_sin_salt={} 
    with open("known-salts.txt") as fs:
        salts=[line.strip() for line in fs]
    with open ("top-10000-passwords.txt") as fp:
        for linea_password in fp:
            password_limpia= linea_password.strip()
            hash_password=hashlib.sha1(password_limpia.encode()).hexdigest()
            password_sin_salt[hash_password]=password_limpia

            for salt in salts:
                password_salt1=f"{salt}{password_limpia}"
                password_salt2=f"{password_limpia}{salt}"
                hash_password1=hashlib.sha1(password_salt1.encode()).hexdigest()
                hash_password2=hashlib.sha1(password_salt2.encode()).hexdigest()
                password_con_salt[hash_password1]=password_limpia
                password_con_salt[hash_password2]=password_limpia
    return {"password_sin_salt":password_sin_salt,"password_con_salt":password_con_salt}

diccionario_de_passwords=obtener_password()

def crack_sha1_hash(hash, use_salts = False):
    diccionario=diccionario_de_passwords["password_con_salt"] if use_salts else diccionario_de_passwords["password_sin_salt"]
    return diccionario.get(hash,"PASSWORD NOT IN DATABASE")