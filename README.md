# Simulador de Agrupamento de Formigas (Ant Colony Clustering)

## Sobre o Projeto
Este projeto é uma simulação computacional baseada no comportamento de auto-organização de formigas. Utilizando inteligência de enxame (Swarm Intelligence), o algoritmo demonstra como agentes simples, seguindo regras probabilísticas locais, conseguem agrupar itens que estão espalhados aleatoriamente em um ambiente.

## Como Funciona o Algoritmo
O ambiente é uma grade de 50x50 com bordas infinitas. O sistema inicializa com:
* **15 Formigas:** Agentes autônomos que se movem em direções aleatórias.
* **600 Itens:** Distribuídos aleatoriamente pela grade no instante inicial.

**Regras de Decisão:**
As formigas tomam decisões de pegar ou largar itens baseadas na densidade ($f$) de itens em sua vizinhança local (raio de visão = 1). As probabilidades seguem o modelo clássico:
1. **Pegar um item:** A probabilidade é maior quando o item está isolado.
2. **Largar um item:** A probabilidade é maior quando já existem muitos itens ao redor (estimulando a formação de montes).
