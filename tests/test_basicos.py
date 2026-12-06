"""Testes unitários para o módulo de lógica básica."""

import unittest

from src.logica.basicos import (
    eh_palindromo,
    eh_primo,
    fatorial_iterativo,
    fatorial_recursivo,
    fibonacci,
    fizzbuzz,
)


class TestBasicos(unittest.TestCase):
    def test_fatorial(self) -> None:
        for fn in (fatorial_iterativo, fatorial_recursivo):
            self.assertEqual(fn(0), 1)
            self.assertEqual(fn(1), 1)
            self.assertEqual(fn(5), 120)
            with self.assertRaises(ValueError):
                fn(-1)

    def test_fibonacci(self) -> None:
        self.assertEqual([fibonacci(i) for i in range(7)], [0, 1, 1, 2, 3, 5, 8])
        self.assertEqual(fibonacci(30), 832040)
        with self.assertRaises(ValueError):
            fibonacci(-3)

    def test_eh_primo(self) -> None:
        self.assertFalse(eh_primo(0))
        self.assertFalse(eh_primo(1))
        self.assertTrue(eh_primo(2))
        self.assertTrue(eh_primo(17))
        self.assertFalse(eh_primo(18))

    def test_eh_palindromo(self) -> None:
        self.assertTrue(eh_palindromo("Ame a ema"))
        self.assertTrue(eh_palindromo("Socorram-me, subi no onibus em Marrocos"))
        self.assertFalse(eh_palindromo("Python"))

    def test_fizzbuzz(self) -> None:
        esperado = [
            "1",
            "2",
            "Fizz",
            "4",
            "Buzz",
            "Fizz",
            "7",
            "8",
            "Fizz",
            "Buzz",
            "11",
            "Fizz",
            "13",
            "14",
            "FizzBuzz",
        ]
        self.assertEqual(fizzbuzz(15), esperado)
        with self.assertRaises(ValueError):
            fizzbuzz(0)


if __name__ == "__main__":
    unittest.main()
