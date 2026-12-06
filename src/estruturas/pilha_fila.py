"""Implementações de Pilha (LIFO), Fila (FIFO) e aplicação prática."""

from collections import deque
from typing import Generic, TypeVar

T = TypeVar("T")


class Pilha(Generic[T]):
    """Estrutura de dados Pilha (Last-In, First-Out)."""

    def __init__(self) -> None:
        self._itens: list[T] = []

    def empilhar(self, item: T) -> None:
        """Adiciona um item no topo da pilha. Complexidade: O(1)."""
        self._itens.append(item)

    def desempilhar(self) -> T:
        """Remove e retorna o item do topo da pilha. Complexidade: O(1)."""
        if self.esta_vazia():
            raise IndexError("Não é possível desempilhar de uma pilha vazia.")
        return self._itens.pop()

    def topo(self) -> T:
        """Retorna o item do topo sem removê-lo. Complexidade: O(1)."""
        if self.esta_vazia():
            raise IndexError("A pilha está vazia.")
        return self._itens[-1]

    def esta_vazia(self) -> bool:
        """Retorna True se a pilha não possuir elementos."""
        return len(self._itens) == 0

    def __len__(self) -> int:
        return len(self._itens)


class Fila(Generic[T]):
    """Estrutura de dados Fila (First-In, First-Out) apoiada em deque."""

    def __init__(self) -> None:
        self._itens: deque[T] = deque()

    def enfileirar(self, item: T) -> None:
        """Adiciona um item ao final da fila. Complexidade: O(1)."""
        self._itens.append(item)

    def desenfileirar(self) -> T:
        """Remove e retorna o primeiro item da fila. Complexidade: O(1)."""
        if self.esta_vazia():
            raise IndexError("Não é possível desenfileirar de uma fila vazia.")
        return self._itens.popleft()

    def frente(self) -> T:
        """Retorna o primeiro item da fila sem removê-lo. Complexidade: O(1)."""
        if self.esta_vazia():
            raise IndexError("A fila está vazia.")
        return self._itens[0]

    def esta_vazia(self) -> bool:
        """Retorna True se a fila não possuir elementos."""
        return len(self._itens) == 0

    def __len__(self) -> int:
        return len(self._itens)


def parenteses_balanceados(expressao: str) -> bool:
    """Valida se parênteses, colchetes e chaves estão balanceados usando Pilha."""
    pares = {")": "(", "]": "[", "}": "{"}
    aberturas = set(pares.values())
    pilha: Pilha[str] = Pilha()

    for caractere in expressao:
        if caractere in aberturas:
            pilha.empilhar(caractere)
        elif caractere in pares:
            if pilha.esta_vazia() or pilha.desempilhar() != pares[caractere]:
                return False
    return pilha.esta_vazia()
