import random
import string

senha = ""
senha = senha + random.choice(string.ascii_uppercase)
senha = senha + random.choice(string.ascii_lowercase)
senha = senha + random.choice(string.digits)
senha = senha + random.choice("!@#$%")

tudo = string.ascii_letters + string.digits + "!@#$%"
for i in range(8):
    senha = senha + random.choice(tudo)

lista = list(senha)
random.shuffle(lista)
senha_final = "".join(lista)

print("Senha SUPER FORTE:")
print(senha_final)
