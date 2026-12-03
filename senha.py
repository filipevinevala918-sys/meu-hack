senha = input("Escreve a tua senha: ")
pontos = 0
tem_numero = False
tem_maiuscula = False
tem_simbolo = False
for c in senha:
    if c.isdigit():
        tem_numero = True
    if c.isupper():
        tem_maiuscula = True
    if c in "!@#$%":
        tem_simbolo = True
if len(senha) >= 8:
    pontos = pontos + 1
if tem_numero:
    pontos = pontos + 1
if tem_maiuscula:
    pontos = pontos + 1
if tem_simbolo:
    pontos = pontos + 1
print("Total:", pontos)
if pontos == 4:
    print("SUPER FORTE!")
elif pontos >= 2:
    print("MEDIA!")
else:
    print("FRACA!")
