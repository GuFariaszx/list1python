n1 = float(input(f"Digite o primeiro número: "))
n2 = float(input(f"Digite o segundo número: "))

soma = n1 + n2
diferenca = n1 - n2
produto = n1 * n2

if n2 != 0:
    divisaoReal = n1 / n2
    resto = n1 % n2

print(f"A soma é {soma}")
print(f"A diferença é {diferenca}")
print(f"O produto é {produto}")
print(f"A divisão real é {divisaoReal:.2f}")
print(f"O Resto é {resto}")