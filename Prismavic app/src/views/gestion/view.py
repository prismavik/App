import flet as ft

def get_gestion_view() -> ft.Control:
    """
    Retorna la vista de Gestión con el control manual de actuadores.
    """
    
    # --- 1. Bomba de Agua Principal (Switch) ---
    # Un switch simple para encender o apagar el flujo de agua.
    water_pump_switch = ft.Switch(
        label="Bomba de Agua Principal",
        value=True,  # Asumimos que por defecto está encendida
        active_color=ft.Colors.BLUE_500,
        on_change=lambda e: print(f"Bomba de agua: {'ON' if e.control.value else 'OFF'}")
    )

    # --- 2. Oxigenador (Switch) ---
    air_pump_switch = ft.Switch(
        label="Oxigenador / Bomba de Aire",
        value=True,
        active_color=ft.Colors.LIGHT_BLUE_400,
        on_change=lambda e: print(f"Oxigenador: {'ON' if e.control.value else 'OFF'}")
    )

    # --- 3. Iluminación LED (Slider) ---
    # Un slider es perfecto para atenuar o aumentar la intensidad de las luces de crecimiento.
    lights_slider = ft.Slider(
        min=0,
        max=100,
        divisions=10,  # Saltos del 10%
        label="{value}%",
        value=80,      # Valor inicial
        active_color=ft.Colors.YELLOW_600,
        on_change=lambda e: print(f"Intensidad de luz al {e.control.value}%")
    )
    lights_control = ft.Column(
        controls=[
            ft.Text("Intensidad de Iluminación LED", weight=ft.FontWeight.W_500),
            lights_slider
        ]
    )

    # --- 4. Alimentador Automático (Dropdown) ---
    # Dropdown para elegir el modo de operación del alimentador de peces.
    feeder_dropdown = ft.Dropdown(
        label="Modo de Alimentación",
        width=300,
        options=[
            ft.dropdown.Option("Automático (Horario)"),
            ft.dropdown.Option("Manual (Forzar ahora)"),
            ft.dropdown.Option("Apagado / Mantenimiento"),
        ],
        value="Automático (Horario)",
        # Elimina el on_change de aquí
    )

    # Asígnalo después de la creación
    def dropdown_changed(e):
        print(f"Modo de alimentación cambiado a: {e.control.value}")

    feeder_dropdown.on_change = dropdown_changed

    # --- 5. Válvula de Drenaje (Switch con advertencia) ---
    # Ideal para limpieza, usualmente apagada.
    drain_valve_switch = ft.Switch(
        label="Válvula de Drenaje (¡Precaución!)",
        value=False,
        active_color=ft.Colors.RED_500,
        on_change=lambda e: print(f"Válvula de drenaje: {'ABIERTA' if e.control.value else 'CERRADA'}")
    )

    # --- Estructura Visual (Tarjetas para que se vea limpio) ---
    def create_card(title: str, icon: str, control_content: ft.Control):
        return ft.Card(
            elevation=2,
            content=ft.Container(
                padding=20,
                content=ft.Column([
                    ft.Row([
                        ft.Icon(icon, color=ft.Colors.BLUE_GREY_400),
                        ft.Text(title, size=18, weight=ft.FontWeight.BOLD)
                    ]),
                    ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
                    control_content
                ])
            )
        )

    # Agrupamos todos los controles en un layout principal
    main_layout = ft.Column(
        controls=[
            ft.Text("Panel de Control de Actuadores", size=24, weight=ft.FontWeight.BOLD),
            ft.Text("Gestión manual y configuración de los sistemas físicos del cultivo.", color=ft.Colors.GREY_500),
            ft.Divider(height=20),
            
            # Tarjeta de Control de Agua
            create_card("Sistema de Agua", ft.Icons.WATER_DROP, ft.Column([water_pump_switch, drain_valve_switch])),
            
            # Tarjeta de Aireación
            create_card("Aireación", ft.Icons.AIR, air_pump_switch),
            
            # Tarjeta de Iluminación
            create_card("Iluminación", ft.Icons.LIGHTBULB_OUTLINE, lights_control),
            
            # Tarjeta de Alimentación
            create_card("Alimentador", ft.Icons.RESTAURANT, feeder_dropdown),
        ],
        scroll=ft.ScrollMode.AUTO,
        spacing=15,
        expand=True
    )

    return ft.Container(
        content=main_layout,
        padding=20,
        expand=True
    )