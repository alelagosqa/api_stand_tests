"""Creacion de autotest a partir de listas de comprobacion"""

import sender_stand_request
import data

#Cambia los valores del parametro firstname
def get_user_body(first_name):
    current_body = data.user_body.copy()
    current_body["firstName"] = first_name
    return current_body

""" PRUEBAS POSITIVAS """
def positive_assert(first_name):
    # El cuerpo de la solicitud actualizada se guarda en la variable user_body
    user_body = get_user_body(first_name)
    # El resultado de la solicitud para crear un/a nuevo/a usuario/a se guarda en la variable user_response
    user_response = sender_stand_request.post_new_user(user_body)

    # Comprueba si el código de estado es 201
    assert user_response.status_code == 201
    # Comprueba que el campo authToken está en la respuesta y contiene un valor
    assert user_response.json()["authToken"] != ""

    # El resultado de la solicitud de recepción de datos de la tabla "user_model" se guarda en la variable "users_table_response"
    users_table_response = sender_stand_request.get_users_table()

    # String que debe estar en el cuerpo de respuesta
    str_user = user_body["firstName"] + "," + user_body["phone"] + "," \
               + user_body["address"] + ",,," + user_response.json()["authToken"]

    # Comprueba si el usuario o usuaria existe y es único/a
    assert users_table_response.text.count(str_user) == 1

    print("\n")
    print(user_response.status_code)
    print(user_response.json())
    print(users_table_response.text.count(str_user))

# Prueba creacion de nuevo usuario 2 caracteres
def test_create_user_2_letter_in_first_name_get_success_response():
    print("\nPRUEBA POSITIVA: nombre con 2 caracteres")
    positive_assert("Aa")
# Prueba creacion de nuevo usuario 15 caracteres
def test_create_user_15_letter_in_first_name_get_success_response():
    print("\nPRUEBA POSITIVA: nombre con 15 caracteres")
    positive_assert("Aaaaaaaaaaaaaaa")

""" PRUEBAS NEGATIVAS """
def negative_assert_symbol(first_name):
    user_body = get_user_body(first_name)
    user_response = sender_stand_request.post_new_user(user_body)

    assert user_response.status_code == 400
    assert user_response.json()["message"] == "Has introducido un nombre de usuario no válido. " \
                                         "El nombre solo puede contener letras del alfabeto latino, " \
                                         "la longitud debe ser de 2 a 15 caracteres."

    print(f"status_negativo:{user_response.status_code}")
    print(f"Mensaje: {user_response.json()}")

def test_create_user_1_letter_in_first_name_get_error_response():
    print("\nPRUEBA NEGATIVA: nombre con un caracter")
    negative_assert_symbol("a")

def test_create_user_16_letter_in_first_name_get_error_response():
    print("\nPRUEBA NEGATIVA: Nombre con 16 caracteres")
    negative_assert_symbol("Aaaaaaaaaaaaaaaa")

def test_create_user_has_space_in_first_name_get_error_response():
    print("\nPRUEBA NEGATIVA: palabras con especios")
    negative_assert_symbol("Aaaa a")

def test_create_user_english_letter_in_first_name_get_success_response():
    positive_assert("QWErty")

def test_create_user_has_special_symbol_in_first_name_get_error_response():
    print("\nPRUEBA NEGATIVA: Palabras con simbolos especiales")
    negative_assert_symbol("\"№%@\",")

def test_create_user_has_number_in_first_name_get_error_response():
    print("\nPRUEBA NEGATIVA: Contiene numero en el primer nombre")
    negative_assert_symbol("123")

""" NO INFORMATION TEST"""
def negative_assert_no_firstname(user_body):
    user_response=sender_stand_request.post_new_user(user_body)
    assert user_response.status_code == 400
    assert user_response.json()["code"] == 400
    assert user_response.json()["message"] == "No se han aprobado todos los parámetros requeridos"

    print(user_response.status_code)
    print(user_response.json())

def test_create_user_no_first_name_get_error_response():
    # El diccionario con el cuerpo de la solicitud se copia del archivo "data" a la variable "user_body"
    # De lo contrario, se podrían perder los datos del diccionario de origen
    user_body = data.user_body.copy()
    # El parámetro "firstName" se elimina de la solicitud
    user_body.pop("firstName")
    # Comprueba la respuesta
    print("\nPRUEBA NEGATIVA: No hay parametro firstname")
    negative_assert_no_firstname(user_body)

def test_create_user_empty_first_name_get_error_response():
    # El cuerpo de la solicitud actualizada se guarda en la variable user_body
    user_body = get_user_body("")
    # Comprueba la respuesta
    print("\nPRUEBA NEGATIVA: El parametro firstname tiene un string vacio")
    negative_assert_no_firstname(user_body)

def test_create_user_number_type_first_name_get_error_response():
    user_body = get_user_body(12)
    user_response = sender_stand_request.post_new_user(user_body)
    assert user_response.status_code == 400
    print("\nPRUEBA NEGATIVA: El tipo del parámetro firstName es un número")

