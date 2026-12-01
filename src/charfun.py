
import unicodedata


def esPalindromo(cadena):
    """
    Comprueba si una cadena es palindroma.
    Ignora espacios, signos de puntuacion, tildes y mayusculas.
    """

    # Comprobar que el dato recibido es una cadena
    if not isinstance(cadena, str):
        return False

    # Pasar la cadena a minusculas
    cadena = cadena.lower()

    # Eliminar tildes y dieresis
    cadena = unicodedata.normalize("NFD", cadena)
    cadena = "".join(
        caracter for caracter in cadena
        if unicodedata.category(caracter) != "Mn"
    )

    # Eliminar espacios y signos de puntuacion
    cadena_limpia = "".join(
        caracter for caracter in cadena
        if caracter.isalnum()
    )

    # Comparar la cadena con su version invertida
    return cadena_limpia == cadena_limpia[::-1]


if __name__ == "__main__":

    while True:
        frase = input("Introduce una frase (o escribe 'salir' para terminar): ")

        if frase.lower() == "salir":
            print("Programa finalizado.")
            break

        if esPalindromo(frase):
            print("La frase es palindroma.")
        else:
            print("La frase no es palindroma.")
