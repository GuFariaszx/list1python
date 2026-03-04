i = float(input("Digite qual a sua idade: "))

if i >= 18:
    print("Você é Adulto")
elif i >= 5 and i <= 12:
    print("Você é Infantil")
elif i >= 13 and i <= 17:
    print("Você é Juvenil")
else:
    print("Idade Invalida")