p = float(input("Digite a sua nota de presença: "))
m = float(input("Digite a sua média: "))

if m >= 7 and p >= 75:
    print(f"O Aluno foi aprovado! Com presença igual á {p}, e com média igual á {m}")
else:
    print(f"O Aluno foi reprovado! Presença: {p} e Média: {m}")