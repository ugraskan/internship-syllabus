def password_validator():
    while True:
        password = str(input("Parolanizi girin:"))
        if not any(c.isupper() for c in password):
            print("Sifrenizde en az bir buyuk harf bulunmali")
            continue
        if not any(c.isdigit() for c in password):
            print("Sifrenizde en az bir rakam bulunmali")
            continue

        punctuation_chars = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
        if not any(c in punctuation_chars for c in password):
            print("Sifrenizde en az bir ozel karakter(!, ?, @ vs.) bulunmali")
            continue

        if not (password.lower().find('parola') == -1):
            print("Sifrenizde 'parola' kelimesi bulunmamali")
            continue

        if not (7 < len(password) < 31):
            print("Sifreniz 8 ile 30 karakter arasinda olmali")
            continue
        return ("Sifre kabul edildi: " + password)
