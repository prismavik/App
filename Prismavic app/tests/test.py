import flet as ft

def main(page: ft.Page):
    # Esto imprimirá en tu consola la lista de iconos disponibles
    print(dir(ft.icons)) 
    
ft.app(target=main)