# CALCULADORA 


# inicio

     # usar listas pra exibir as possibilidades
     # perguntar qual assunto é
# calculo
   # apos escolher o assunto corretamente sem nenuma possibilidade de erro perguntar os dados necessarios para efetuar a equaçao
     # se os dados nao forem apresentados corretamente da uma rapida explicacao sobre o assunto
   # efetuar o calculo e exibir o resultado e como chegou nele
#final
   # perduntar de deseja encerrar ou continuar para outro calculo


assuntos = {
    "soma": {},
    "divisao": {},
    "multiplicaçao": {},
    "geometria": {
        "geometria plana": {
            "cubo": {},
            "circulo": {},
            "triangulo": {},
        },
        "geometria espacial": {
            "cubo": {},
            "retangulo": {},
            "esfera": {},
        },
    },
    "teoremas de pitagoras": {},
}
def escolher(opcoes):
    nomes = list(opcoes.keys())
    for i, nome in enumerate(nomes):
        print(i, nome)

    while True:
        try:
            n = int(input("Escolha um número: "))
            if 0 <= n < len(nomes):
                break
        except ValueError:
            pass
        print("Opção inválida, tente de novo.")

    return nomes[n]
def menu(opcoes):
    caminho = []
    while opcoes:                  # enquanto houver subdivisões
        escolha = escolher(opcoes)
        caminho.append(escolha)
        opcoes = opcoes[escolha]   # desce um nível
        if opcoes:
            print(f"\nEscolha dentro de {escolha}:")
    return caminho

caminho = menu(assuntos)
print("\nVocê escolheu:", " > ".join(caminho))
