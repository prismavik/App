import flet as ft
from src.config.i18n import i18n
from src.views.dashboard.view import get_dashboard_view
from src.views.gestion.view import get_gestion_view

def get_main_layout(page: ft.Page):
    
    system_dropdown = ft.Dropdown(
        label=i18n.get("sys_select_label"),
        value="SYS_01",
        options=[
            ft.dropdown.Option("SYS_01", "Sistema Acuapónico - Peces & Lechugas"),
            ft.dropdown.Option("SYS_02", "Sistema Hidropónico - Tomates NPK"),
        ],
        width=350,
    )

    tabs_control = ft.Tabs(
        length=5,  # Es obligatorio definir el número total de pestañas
        selected_index=0,
        animation_duration=300,
        expand=True,
        content=ft.Column(
            expand=True,
            controls=[
                # 1. Las cabeceras (los botones de arriba)
                ft.TabBar(
                    tabs=[
                        ft.Tab(label=i18n.get("tab_stats")),
                        ft.Tab(label=i18n.get("tab_gestion")),
                        ft.Tab(label=i18n.get("tab_historicos")),
                        ft.Tab(label=i18n.get("tab_blog")),
                        ft.Tab(label=i18n.get("tab_otros")),
                    ]
                ),
                # 2. Las vistas/contenidos correspondientes (abajo)
                ft.TabBarView(
                    expand=True,
                    controls=[
                        get_dashboard_view(),  # Contenido para 'tab_stats'
                        get_gestion_view(),  # Contenido para 'tab_gestion'
                        get_dashboard_view(),  # Contenido para 'tab_historicos'
                        get_dashboard_view(),  # Contenido para 'tab_blog'
                        get_dashboard_view(),  # Contenido para 'tab_otros'
                    ]
                ),
            ]
        )
    )

    layout = ft.Column(
        controls=[
            ft.Row(
                controls=[
                    ft.Text(i18n.get("app_title"), size=26, weight=ft.FontWeight.W_900, expand=True),
                    system_dropdown
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            ),
            ft.Divider(),
            tabs_control
        ],
        expand=True
    )

    return layout