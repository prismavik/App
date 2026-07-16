import flet as ft
from src.views.main_layout import get_main_layout

def main(page: ft.Page):
    page.title = "Panel de Control"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO
    
    layout_principal = get_main_layout(page)
    
    page.controls.clear()
    page.add(layout_principal)
    page.update()

if __name__ == "__main__":
    # CORRECCIÓN: Se actualiza ft.app() a ft.run() para compatibilidad >= 0.80.0
    ft.run(main)