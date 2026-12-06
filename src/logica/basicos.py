"""Exercícios fundamentais de lógica de programação em Python."""

from functools import lru_cache


def fatorial_iterativo(n: int) -> int:
    """Calcula o fatorial de n de forma iterativa. Complexidade: O(n)."""
    if n < 0:
        raise ValueError("n deve ser um inteiro não negativo.")
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


def fatorial_recursivo(n: int) -> int:
    """Calcula o fatorial de n de forma recursiva. Complexidade: O(n)."""
    if n < 0:
        raise ValueError("n deve ser um inteiro não negativo.")
    if n <= 1:
        return 1
    return n * fatorial_recursivo(n - 1)


@lru_cache(maxsize=None)
def fibonacci(n: int) -> int:
    """Retorna o n-ésimo termo da sequência de Fibonacci com memoização. Complexidade: O(n)."""
    if n < 0:
        raise ValueError("n deve ser um inteiro não negativo.")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def eh_primo(n: int) -> bool:
    """Verifica se n é um número primo. Complexidade: O(sqrt(n))."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limite = int(n**0.5) + 1
    for divisor in range(3, limite, 2):
        if n % divisor == 0:
            return False
    return True


def eh_palindromo(texto: str) -> bool:
    """Verifica se texto é palíndromo, ignorando maiúsculas, espaços e pontuação."""
    limpo = "".join(c.lower() for c in texto if c.isalnum())
    return limpo == limpo[::-1]


def fizzbuzz(limite: int) -> list[str]:
    """Gera a sequência FizzBuzz de 1 até limite."""
    if limite < 1:
        raise ValueError("limite deve ser maior ou igual a 1.")
    saida: list[str] = []
    for numero in range(1, limite + 1):
        if numero % 15 == 0:
            saida.append("FizzBuzz")
        elif numero % 3 == 0:
            saida.append("Fizz")
        elif numero % 5 == 0:
            saida.append("Buzz")
        else:
            saida.append(str(numero))
    return saida
