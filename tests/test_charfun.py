
import unittest

from src.charfun import esPalindromo


class TestEsPalindromo(unittest.TestCase):

    def test_varios_palindromos(self):
        casos = [
            ("Ana", True),
            ("Hola", False),
            ("La ruta nos aporto otro paso natural", True),
            ("Anita lava la tina", True),
            ("Dabale arroz a la zorra el abad", True),
            ("¿Acaso hubo búhos acá?", True),
            ("Python", False)
        ]

        for frase, resultado_esperado in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), resultado_esperado)

    def test_cadena_vacia(self):
        self.assertEqual(esPalindromo(""), True)

    def test_numero(self):
        self.assertEqual(esPalindromo(123), False)

    def test_valor_none(self):
        self.assertEqual(esPalindromo(None), False)


if __name__ == "__main__":
    unittest.main()

