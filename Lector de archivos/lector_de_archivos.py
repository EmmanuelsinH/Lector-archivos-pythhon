import os

class LectorArchivo:
    def __init__(self, ruta):
        if not ruta or not isinstance(ruta, str):
            raise ValueError("Ruta inválida")
        self._ruta = ruta
        self._contenido = None

    @property
    def ruta(self):
        return self._ruta

    @property
    def contenido(self):
        return self._contenido

    def leer(self):
        try:
            with open(self._ruta, "r", encoding="utf-8") as archivo:
                self._contenido = archivo.read()
        except FileNotFoundError:
            raise ValueError("El archivo no existe")
        except Exception as e:
            raise ValueError(f"Error al leer el archivo: {e}")

    def obtener_contenido(self):
        if self._contenido is None:
            raise ValueError("Primero debes leer el archivo")
        return self._contenido


if __name__ == "__main__":
    ruta = os.path.join(os.path.dirname(__file__), "archivo.txt")
    lector = LectorArchivo(ruta)
    lector.leer()
    print(lector.obtener_contenido())