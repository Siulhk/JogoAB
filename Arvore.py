
class Node:
    char = None

    def __init__(self, char):
        self.char = char
        self.left = None
        self.right = None

#raiz
firstnode = Node("R")
#esquerda
secondnode = Node("e")
#direita
thirdnode = Node("d")
#esquerdaEsquerda
fourthnode = Node("ee")
#esquerdaDireita
fifthnode = Node("ed")
#EEE
sixthnode = Node("eee")
#EED
seventhnode = Node("eed")
#EEDE
eighthnode = Node("EEDE")
#EEDED
nononode = Node("EEDED")

firstnode.left = secondnode
firstnode.right = thirdnode
secondnode.left = fourthnode
secondnode.right = fifthnode
fourthnode.left = sixthnode
fifthnode.right = seventhnode
seventhnode.left = eighthnode


