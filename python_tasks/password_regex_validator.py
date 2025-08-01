import re

def password_regex_validator():
    while True:
        password = str(input("Parolanizi girin:"))
        pattern = r"^(?=.*[A-Z])(?=.*\d)(?=.*[^\w\s])(?!.*parola)(?=.{8,30}).*$"
        if(bool(re.match(pattern,password,re.IGNORECASE))):
            return ("Sifre kabul edildi: " + password)
        else:
            print(("Sifreniz istenen kurallara uymuyor, lutfen tekrar deneyin."))
            continue
    