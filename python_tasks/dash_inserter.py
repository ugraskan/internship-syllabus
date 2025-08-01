def dash_inserter():
    number = str(input("Bir sayi giriniz: "))
    result = [number[0]]
    for i in range(1,len(number)):
        if(int(number[i-1]) % 2 == 1) and (int(number[i]) % 2 == 1):
            result.append("-")
        result.append(number[i])
    return ("Sonuc: " + ''.join(result))