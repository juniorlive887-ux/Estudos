"""Algoritmos clássicos de busca e ordenação."""

from typing import TypeVar

T = TypeVar("T", int, float, str)


def busca_linear(lista: list[T], alvo: T) -> int:
    """Retorna o índice do alvo na lista ou -1 se não existir. Complexidade: O(n)."""
    for indice, valor in enumerate(lista):
        if valor == alvo:
            return indice
    return -1


def busca_binaria(lista_ordenada: list[T], alvo: T) -> int:
    """Busca o alvo em uma lista ordenada usando busca binária. Complexidade: O(log n)."""
    inicio = 0
    fim = len(lista_ordenada) - 1

    while inicio <= fim:
        meio = (inicio + fim) // 2
        chute = lista_ordenada[meio]
        if chute == alvo:
            return meio
        if chute < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1


def bubble_sort(lista: list[T]) -> list[T]:
    """Retorna uma nova lista ordenada com Bubble Sort. Complexidade: O(n^2)."""
    resultado = lista.copy()
    n = len(resultado)
    for i in range(n):
        trocou = False
        for j in range(0, n - i - 1):
            if resultado[j] > resultado[j + 1]:
                resultado[j], resultado[j + 1] = resultado[j + 1], resultado[j]
                trocou = True
        if not trocou:
            break
    return resultado


def merge_sort(lista: list[T]) -> list[T]:
    """Retorna uma nova lista ordenada com Merge Sort. Complexidade: O(n log n)."""
    if len(lista) <= 1:
        return lista.copy()

    meio = len(lista) // 2
    esquerda = merge_sort(lista[:meio])
    direita = merge_sort(lista[meio:])
    return _intercalar(esquerda, direita)


def _intercalar(esquerda: list[T], direita: list[T]) -> list[T]:
    """Combina duas listas ordenadas em uma única lista ordenada."""
    resultado: list[T] = []
    i = j = 0

    while i < len(esquerda) and j < len(direita):
        if esquerda[i] <= direita[j]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1

    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado
