import pytest
from katas import digitos_a_numero, filtrar_mascotas_prohibidas, UsuarioBanco, procesar_texto


def test_digitos_a_numero_empty():
    assert digitos_a_numero([]) == 0


def test_digitos_a_numero_normal():
    assert digitos_a_numero([5, 7, 2]) == 572


def test_filtrar_mascotas_prohibidas_case_insensitive():
    lista = ["perro", "Mapache", "gato", "tigre"]
    salida = filtrar_mascotas_prohibidas(lista)
    assert "Mapache" not in salida and "tigre" not in salida


def test_transferir_dinero_insuficiente():
    a = UsuarioBanco("A", 50)
    b = UsuarioBanco("B", 20)
    # intentar transferir más de lo que tiene B
    b.transferir_dinero(a, 30)
    assert b.saldo == 20 and a.saldo == 50


def test_procesar_texto_errors():
    with pytest.raises(ValueError):
        procesar_texto("hola", "reemplazar")
    with pytest.raises(ValueError):
        procesar_texto("hola", "eliminar")
