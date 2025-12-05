import os
from time import sleep

from Arvore import firstnode, nononode

s = False

def finalS():
    print("Você: Espere senhor fantasma! Antes de partir diga-me!")
    sleep(1)
    print("Você: Qual é o sentido da vida!?")
    sleep(1)
    print("Enquanto a figura esmaece, sua mão alcança seu ombro e então ela diz...")
    sleep(1)
    print("Daniel")
    sleep(2)

def secret():
    nononode.char = "S"
def ABBUSCA(node,x):
    if node is not None:
        if node.char == x:
            strAB(node)
        ABBUSCA(node.left,x)
        ABBUSCA(node.right,x)

def strAB(node):
    match node.char:
        case "R":
            print("Você: Vim te exorcizar!")
            sleep(1)
            print("Fantasma: E qual o intuito disto?")

        case "e":
            print("Você: Adquirir está casa para mim!")
            sleep(1)
            print("Fantasma: Pelo menos é sincero. Darei a chance de me convenceres")

        case "d":
            print("você: Eu não sei!")
            sleep(1)
            print("Fantasma:...")
            sleep(1)
            print("Fantasma: Morra.")
            sleep(1)
            print("Você morreu. Que anticlimático...")
            os.system("pause")
            exit()

        case "ee":
            print("Você: Nossa, que gentil da sua parte! Muito obrigado!")
            sleep(1)
            print("Fantasma: Gostei de sua atitude... ")
            sleep(1)
            print("Fantasma: Diga-me o que eu ganho partindo deste mundo?")
            sleep(1)

        case "ed":
            print("Você: Você não tem escolha fantasma!")
            sleep(1)
            print("Fantasma:...")
            sleep(1)
            print("Fantasma: Morra.")
            sleep(1)
            print("Você morreu. Que anticlimático...")
            os.system("pause")
            exit()

        case "eee":
            print("Você: Pior que eu não sei!")
            sleep(1)
            print("Fantasma:...")
            sleep(1)
            print("Fantasma: Vaza.")
            sleep(1)
            print("Você foi expulso da casa... pelo menos não morreu né?")
            os.system("pause")
            exit()

        case "eed":
            print("Você: A libertação de todos os incómodos deste mundo físico e injusto!")
            sleep(1)
            print("Fantasma:...")
            sleep(1)
            print("Fantasma: HAHAHAHAHA... isso mesmo.")
            sleep(1)

        case "EEDE":
            print("Fantasma: Considere está casa caindo aos pedaços sua... Adeus mortal...")
            sleep(1)

def descricao():
    print("Bem vindo a Casa mal assombrada!")
    sleep(1)
    print("Sua missão é explorar a casa e exorcizar o fantasma lá escondido!")
    sleep(1)
    print("Mas tome cuidado!")
    sleep(1)
    print("Suas escolhas podem te levar a RUINA!!!!")
    sleep(1)
    input("Aperte Enter para continuar...")
    os.system("cls")
    print("Ao se aproximar da estrutura degradada...")
    sleep(1)
    print("Você percebe nitidamente sua idade, seu aspecto decatente, o ranger de seu interior. ")
    sleep(1)
    print("Você sente um calafrio, mas decide entrar mesmo assim...")
    sleep(1)
def escolha1():
    print("Você quer entrar na sala de estar ou sala de jantar?")
    escolha = input("> ")
    if escolha == "sala de estar":
        os.system("cls")
        print("Você entra na sala de estar.")
        sleep(1)
        print("Ao entrar, você vê um cachorro dormindo...")
        sleep(1)
        print("Você acorda o cachorro?")
        cachorro = input("> ")
        if cachorro == "sim":
            print("O cachorro acorda e ataca você ferozmente...")
            sleep(1)
            print("Você morreu...")
            exit()
        elif cachorro == "nao":
            print("Você decide não incomodar o cão e voltar por onde veio.")
            escolha1()
        else:
            print("Escolha invalida")
    elif escolha == "sala de jantar":
        os.system("cls")
        print("Ao adentrar na sala de jantar, você se depara com uma porta que leva a um porão e outra a cozinha.")
        os.system("pause")
        escolha2()

    else:
        print("Escolha invalida.")
        escolha1()

def escolha2():
    os.system("cls")
    print("Você deseja entrar no porão ou na cozinha?")
    escolha = input("> ")
    if escolha == "cozinha":
        print("Você entra na cozinha e avista uma luz vindo da geladeira...")
        sleep(1)
        print("Você abre a geladeira para verificar a luz?")
        geladeira = input("> ")
        if geladeira == "sim":
            print("Você abre a geladeira e encontra um papel")
            sleep(1)
            print("Nele está escrito 'Qual o sentido da vida?'")
            secret()
            sleep(1)
            print("Você pega o papel e volta para a sala de jantar...")
            escolha2()
        elif geladeira == "nao":
            print("Você decide não investigar e voltar para a sala de jantar...")
            sleep(2)
            escolha2()
        else:
            print("Escolha invalida")
    elif escolha == "porao":
        print("Você entra no porão...")
        sleep(1)
        print("Seus cabelos se arrepiam ao compreender o que está em sua frente...")
        sleep(1)
        print("Uma aparição fantasmagórica se formando em usa frente...")
        sleep(1)
        print("Ela te percebe e pergunta 'Por que me incomodas?'")
        ABBUSCA(firstnode,"R")
        print("Adquirir está casa para mim! = e     Eu não sei! = d")
        x = input("> ")
        ABBUSCA(firstnode, x)
        print("Nossa, que gentil da sua parte! Muito obrigado! = ee     Você não tem escolha fantasma! = ed")
        x = input("> ")
        ABBUSCA(firstnode, x)
        print("Pior que eu não sei! = eee       A libertação de todos os incómodos deste mundo físico e injusto! = eed")
        x = input("> ")
        ABBUSCA(firstnode, x)
        ABBUSCA(firstnode, "EEDE")
    else:
        print("Escolha invalida.")
        escolha2()
