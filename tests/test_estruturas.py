"""Testes unitários para estruturas de dados."""

import unittest

from src.estruturas.lista_encadeada import ListaEncadeada
from src.estruturas.pilha_fila import Fila, Pilha, parenteses_balanceados


class TestEstruturas(unittest.TestCase):
    def test_pilha(self) -> None:
        pilha: Pilha[int] = Pilha()
        self.assertTrue(pilha.esta_vazia())
        pilha.empilhar(10)
        pilha.empilhar(20)
        self.assertEqual(len(pilha), 2)
        self.assertEqual(pilha.topo(), 20)
        self.assertEqual(pilha.desempilhar(), 20)
        self.assertEqual(pilha.desempilhar(), 10)
        with self.assertRaises(IndexError):
            pilha.desempilhar()

    def test_fila(self) -> None:
        fila: Fila[str] = Fila()
        self.assertTrue(fila.esta_vazia())
        fila.enfileirar("primeiro")
        fila.enfileirar("segundo")
        self.assertEqual(len(fila), 2)
        self.assertEqual(fila.frente(), "primeiro")
        self.assertEqual(fila.desenfileirar(), "primeiro")
        self.assertEqual(fila.desenfileirar(), "segundo")
        with self.assertRaises(IndexError):
            fila.desenfileirar()

    def test_parenteses_balanceados(self) -> None:
        self.assertTrue(parenteses_balanceados("({[a + b] * c})"))
        self.assertTrue(parenteses_balanceados(""))
        self.assertFalse(parenteses_balanceados("([)]"))
        self.assertFalse(parenteses_balanceados("((())"))

    def test_lista_encadeada(self) -> None:
        lista: ListaEncadeada[int] = ListaEncadeada()
        lista.inserir_fim(20)
        lista.inserir_inicio(10)
        lista.inserir_fim(30)
        self.assertEqual(lista.para_lista(), [10, 20, 30])
        self.assertEqual(len(lista), 3)
        self.assertTrue(lista.buscar(20))
        self.assertFalse(lista.buscar(99))

        self.assertTrue(lista.remover(20))
        self.assertTrue(lista.remover(10))
        self.assertFalse(lista.remover(50))
        self.assertEqual(lista.para_lista(), [30])
        self.assertEqual(len(lista), 1)


if __name__ == "__main__":
    unittest.main()
