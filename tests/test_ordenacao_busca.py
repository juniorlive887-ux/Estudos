"""Testes unitários para busca e ordenação."""

import unittest

from src.logica.ordenacao_busca import (
    bubble_sort,
    busca_binaria,
    busca_linear,
    merge_sort,
)


class TestOrdenacaoBusca(unittest.TestCase):
    def test_busca_linear(self) -> None:
        dados = [10, 4, 7, 22, 15]
        self.assertEqual(busca_linear(dados, 22), 3)
        self.assertEqual(busca_linear(dados, 99), -1)

    def test_busca_binaria(self) -> None:
        dados = [2, 5, 8, 12, 16, 23, 38, 56]
        self.assertEqual(busca_binaria(dados, 23), 5)
        self.assertEqual(busca_binaria(dados, 2), 0)
        self.assertEqual(busca_binaria(dados, 40), -1)
        self.assertEqual(busca_binaria([], 10), -1)

    def test_algoritmos_ordenacao(self) -> None:
        original = [38, 27, 43, 3, 9, 82, 10]
        esperado = [3, 9, 10, 27, 38, 43, 82]

        for sort_fn in (bubble_sort, merge_sort):
            self.assertEqual(sort_fn(original), esperado)
            self.assertEqual(sort_fn([]), [])
            self.assertEqual(sort_fn([5]), [5])
        self.assertEqual(original, [38, 27, 43, 3, 9, 82, 10])


if __name__ == "__main__":
    unittest.main()
