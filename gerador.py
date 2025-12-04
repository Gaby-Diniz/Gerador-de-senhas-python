#declara variável chave
chave = input("Digite sua palavra-chave: ")
#string vazia para armazenar a senha.
senha = "" 
#regra de substituição... para cada letra na chave verifica se a letra esta na chave.
for letra in chave:
    if letra in "Aa": 
        #se a senha tiver Aa 
        senha = senha + "+"
    elif letra in "Bb":senha = senha + "-"
    elif letra in "Cc":senha = senha + "2"   
    elif letra in "Dd":senha = senha + "3"
    elif letra in "Ee":senha = senha + "@"
    elif letra in "Ff":senha = senha + "5"
    elif letra in "Rr":senha = senha + "#"
    elif letra in "Ss":senha = senha + "%"
    elif letra in "Mm":senha = senha + "$"

    else: senha = senha + letra
#caso a senha não se encaixe em nenhuma das condições.
print(senha) 