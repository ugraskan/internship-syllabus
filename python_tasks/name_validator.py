import re

def name_validator():
    while True:
        name = str(input("Adinizi girin (örnek: Okan Murat UGRASKAN):"))
        pattern = r"^([A-Z][a-z]+ ){1,}[A-Z]+$"
        if(bool(re.match(pattern,name))):
            return ("Isminizi gecerli sekilde yazdiniz. Isminiz:" + name) 
        else:
            print("Isminizi gecersiz sekilde yazdiniz.")
            continue
        
    