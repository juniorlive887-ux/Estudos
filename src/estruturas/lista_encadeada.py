"""Implementação de Lista Simplesmente Encadeada."""

from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class No(Generic[T]):
    """Nó individual da lista encadeada."""

    def __init__(self, valor: T, proximo: Optional["No[T]"] = None) -> None:
        self.valor = valor
        self.proximo = proximo


class ListaEncadeada(Generic[T]):
    """Lista simplesmente encadeada com operações básicas."""

    def __init__(self) -> None:
        self._cabeca: Optional[No[T]] = None
        self._tamanho = 0

    def inserir_inicio(self, valor: T) -> None:
        """Insere um novo elemento no início da lista. Complexidade: O(1)."""
        self._cabeca = No(valor, self._cabeca)
        self._tamanho += 1

    def inserir_fim(self, valor: T) -> None:
        """Insere um novo elemento ao final da lista. Complexidade: O(n)."""
        novo_no = No(valor)
        if self._cabeca is None:
            self._cabeca = novo_no
        else:
            atual = self._cabeca
            while atual.proximo is not None:
                atual = atual.proximo
            atual.proximo = novo_no
        self._tamanho += 1

    def buscar(self, valor: T) -> bool:
        """Retorna True se o valor estiver presente na lista. Complexidade: O(n)."""
        atual = self._cabeca
        while atual is not None:
            if atual.valor == valor:
                return True
            atual = atual.proximo
        return False

    def remover(self, valor: T) -> bool:
        """Remove a primeira ocorrência do valor, retornando True se removido."""
        anterior: Optional[No[T]] = None
        atual = self._cabeca

        while atual is not None:
            if atual.valor == valor:
                if anterior is None:
                    self._cabeca = atual.proximo
                else:
                    anterior.proximo = atual.proximo
                self._tamanho -= 1
                return True
            anterior = atual
            atual = atual.proximo
        return False

    def para_lista(self) -> list[T]:
        """Converte os elementos da lista encadeada para uma lista Python."""
        itens: list[T] = []
        atual = self._cabeca
        while atual is not None:
            itens.append(atual.valor)
            atual = atual.proximo
        return itens

    def __len__(self) -> int:
        return self._tamanho
