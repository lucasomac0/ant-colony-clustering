import numpy as np
import random
import matplotlib.pyplot as plt
import matplotlib.animation as animation
ORDEM_MATRIZ = 50
NUM_ITERACOES = 100000
RAIO = 3

# a ideia é: criar uma matriz de itens (0 = vazio, 1 = item) e 15 objetos (formigas) que contem coordenadas e a informação de se está carregando algo ou não

class Formiga:
    def __init__(self, item, x, y):
        self.ocupada = item
        self.x = x
        self.y = y

    def andar_cima(self):
        self.x = (self.x - 1) % ORDEM_MATRIZ

    def andar_baixo(self):
        self.x = (self.x + 1) % ORDEM_MATRIZ

    def andar_dir(self):
        self.y = (self.y + 1) % ORDEM_MATRIZ

    def andar_esq(self):
        self.y = (self.y - 1) % ORDEM_MATRIZ


def cria_matriz():
    matrix_items = np.zeros((ORDEM_MATRIZ,ORDEM_MATRIZ), dtype=int)

    count = 0

    while(count < 600):

        i = int(random.randint(0,ORDEM_MATRIZ - 1))
        j = int(random.randint(0,ORDEM_MATRIZ - 1))

        if matrix_items[i][j] == 0:
            matrix_items[i][j] = 1
            count = count + 1

    return matrix_items

def get_densidade(formiga, matrix_items, raio):

    count_items = 0
    count = 0

    for i in range(formiga.x - raio, formiga.x + raio + 1, 1):
        for j in range(formiga.y - raio, formiga.y + raio + 1, 1):
            x_coord = i % ORDEM_MATRIZ
            y_coord = j % ORDEM_MATRIZ
            if matrix_items[x_coord][y_coord] == 1:
                count_items = count_items + 1
            count = count + 1

    densidade = count_items / count

    return densidade

def pegar_largar_item(formiga, matrix_items, k, densidade):
    k1 = k2 = k

    prob_pegar = pow(k1/(k1+densidade),2)
    prob_largar = pow(densidade/(k2+densidade),2)

    # item e formiga livre
    if matrix_items[formiga.x][formiga.y] == 1 and formiga.ocupada == False:
        if random.uniform(0,1) <= prob_pegar:
            matrix_items[formiga.x][formiga.y] = 0
            formiga.ocupada = True

    # vazio e formiga com item
    if matrix_items[formiga.x][formiga.y] == 0 and formiga.ocupada == True:
        if random.uniform(0,1) <= prob_largar:
            matrix_items[formiga.x][formiga.y] = 1
            formiga.ocupada = False

def gerar_matriz_visual(matriz_itens, lista_formigas):
    # a ideia é gerar uma matriz onde 0 = vazio, 1 = item e 2 = formiga pra facilitar a visualizacao
    matriz_visual = np.copy(matriz_itens)

    for formiga in lista_formigas:
        coord_x = formiga.x
        coord_y = formiga.y
        matriz_visual[coord_x][coord_y] = 2

    return matriz_visual

def main():

    matriz_itens = cria_matriz()

    lista_formigas = []

    # cria 15 formigas
    for i in range(15):
        lista_formigas.append(Formiga(False, random.randint(0, ORDEM_MATRIZ-1),random.randint(0, ORDEM_MATRIZ-1)))

    fig, ax = plt.subplots()
    matriz_visual_inicial = gerar_matriz_visual(matriz_itens, lista_formigas)

    imagem = ax.imshow(matriz_visual_inicial, cmap='plasma')

    def atualizar_frame(frame):

        # roda 100 iterações por frame, com 1000 frames temos 100000 iteracoes no total
        for _ in range(100):

            for formiga in lista_formigas:
                f = get_densidade(formiga, matriz_itens, RAIO)
                pegar_largar_item(formiga, matriz_itens, 0.2, f)

                # 0 = cima, 1 = baixo, 2 = esquerda, 3 = direita
                direcao = random.randint(0,3)

                if direcao == 0:
                    formiga.andar_cima()
                elif direcao == 1:
                    formiga.andar_baixo()
                elif direcao == 2:
                    formiga.andar_esq()
                elif direcao == 3:
                    formiga.andar_dir()

        nova_matriz_visual = gerar_matriz_visual(matriz_itens, lista_formigas)
        imagem.set_data(nova_matriz_visual)

        return [imagem]

    ani = animation.FuncAnimation(fig, atualizar_frame, frames=1000, interval=0.01, blit=True)
    plt.show()

if __name__ == "__main__":
    main()
