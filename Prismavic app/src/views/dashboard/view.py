import flet as ft
from src.config.i18n import i18n

# --- Helper Functions ---
def create_data_row(label, value, unit="", status_color=ft.Colors.WHITE, is_subtitle=False):
    weight = ft.FontWeight.BOLD if is_subtitle else ft.FontWeight.NORMAL
    color = ft.Colors.BLUE_200 if is_subtitle else ft.Colors.WHITE
    
    return ft.Row(
        controls=[
            ft.Text(label, expand=True, weight=weight, color=color),
            ft.Text(f"{value} {unit}".strip(), weight=ft.FontWeight.BOLD, color=status_color)
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )

def create_actuator_switch(label, initial_state=False):
    return ft.Row(
        controls=[
            ft.Text(label, expand=True),
            ft.Switch(value=initial_state, active_color=ft.Colors.BLUE_400)
        ], 
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )

def create_status_row(label: str, is_on: bool):
    return ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        controls=[
            ft.Text(label),
            ft.Icon(
                ft.Icons.POWER_SETTINGS_NEW,
                color=ft.Colors.GREEN_400 if is_on else ft.Colors.GREY_400,
                size=20
            )
        ]
    )



def get_dashboard_view():
    title_style = ft.TextStyle(size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_400)

    # --- A. Calidad del Agua ---
    water_card = ft.Card(
        content=ft.Container(
            padding=15,
            content=ft.Column([
                ft.Text(i18n.get("card_water_title"), style=title_style),
                ft.Divider(),
                create_data_row(i18n.get("lbl_ph"), "6.5", "", ft.Colors.GREEN_400),
                create_data_row(i18n.get("lbl_temp"), "24.5", "°C", ft.Colors.GREEN_400),
                create_data_row(i18n.get("lbl_do"), "6.8", "mg/L", ft.Colors.GREEN_400),
                create_data_row(i18n.get("lbl_nh3"), "0.0", "mg/L", ft.Colors.GREEN_400),
                create_data_row(i18n.get("lbl_no2"), "0.0", "mg/L", ft.Colors.GREEN_400),
                create_data_row(i18n.get("lbl_no3"), "45.0", "mg/L", ft.Colors.GREEN_400),
                create_data_row(i18n.get("lbl_kh"), "90", "mg/L", ft.Colors.GREEN_400),
            ])
        ),
        col={"sm": 12, "md": 6, "xl": 4}
    )

    # --- B. Flujo, Nivel y Microclima ---
    environment_card = ft.Card(
        content=ft.Container(
            padding=15,
            content=ft.Column([
                ft.Text(i18n.get("card_env_title"), style=title_style),
                ft.Divider(),
                create_data_row(i18n.get("sub_level_flow"), "", "", is_subtitle=True),
                create_data_row(i18n.get("lbl_level"), "85", "%"),
                create_data_row(i18n.get("lbl_flow"), "1200", "L/h"),
                ft.Container(height=10),
                create_data_row(i18n.get("sub_environmental"), "", "", is_subtitle=True),
                create_data_row(i18n.get("lbl_vpd"), "0.9", "kPa"),
                create_data_row(i18n.get("lbl_par"), "400", "µmol/m²/s"),
            ])
        ),
        col={"sm": 12, "md": 6, "xl": 4}
    )
    actuators_card = ft.Card(
            content=ft.Container(
                padding=15,
                content=ft.Column([
                    ft.Text(i18n.get("card_actuators_title"), style=title_style),
                    ft.Divider(),
                    
                    create_data_row(i18n.get("sub_circ_ox"), "", "", is_subtitle=True),
                    create_status_row(i18n.get("lbl_pump_main"), True), # Estado real (ejemplo)
                    create_status_row(i18n.get("lbl_aeration"), True),
                    
                    ft.Container(height=10),
                    
                    create_data_row(i18n.get("sub_dosing"), "", "", is_subtitle=True),
                    create_status_row(i18n.get("lbl_dose_ph"), False),
                    create_status_row(i18n.get("lbl_dose_nutrients"), False),
                    
                    ft.Container(height=10),
                    
                    create_data_row(i18n.get("sub_climate_light"), "", "", is_subtitle=True),
                    create_status_row(i18n.get("lbl_led_lights"), True),
                    create_status_row(i18n.get("lbl_extractors"), False),
                ])
            ),
            col={"sm": 12, "md": 6, "xl": 4}
        )

    # --- D. Estado de Organismos y Plantas ---
    organisms_card = ft.Card(
        content=ft.Container(
            padding=15,
            content=ft.Column([
                ft.Text(i18n.get("card_org_title"), style=title_style),
                ft.Divider(),
                create_data_row(i18n.get("lbl_org_plantas"), "", "", is_subtitle=True),
                create_data_row(i18n.get("lbl_size"), "15", "cm"),
                create_data_row(i18n.get("lbl_color"), i18n.get("status_normal"), "", ft.Colors.GREEN_400),
                create_data_row(i18n.get("lbl_flowering"), i18n.get("status_vegetative")),
                create_data_row(i18n.get("lbl_maturation"), "14", "Días", ft.Colors.AMBER_400),
                ft.Container(height=10),
                create_data_row(i18n.get("lbl_org_peces"), "", "", is_subtitle=True),
                create_data_row(i18n.get("lbl_weight"), "250", "g"),
                create_data_row(i18n.get("lbl_behavior"), i18n.get("status_active"), "", ft.Colors.GREEN_400),
            ])
        ),
        col={"sm": 12, "md": 6, "xl": 4}
    )

    # --- E. Gestión de Energía y Respaldo ---
    status_text = ft.Text(i18n.get("val_ls_inactive"), color=ft.Colors.GREEN_400, weight=ft.FontWeight.BOLD)

    def on_load_shedding_change(e):
        status_text.value = i18n.get("val_ls_active") if e.control.value else i18n.get("val_ls_inactive")
        status_text.color = ft.Colors.RED_400 if e.control.value else ft.Colors.GREEN_400
        e.control.page.update()

    energy_card = ft.Card(
        content=ft.Container(
            padding=15,
            content=ft.Column([
                ft.Text(i18n.get("card_energy_title"), style=title_style),
                ft.Divider(),
                ft.Row([
                    ft.Icon(ft.Icons.POWER, color=ft.Colors.GREEN_400),
                    ft.Text(i18n.get("lbl_power_source"), weight=ft.FontWeight.BOLD),
                    ft.Text(i18n.get("val_power_main"))
                ]),
                ft.Row([
                    ft.Icon(ft.Icons.BATTERY_CHARGING_FULL, color=ft.Colors.BLUE_400),
                    ft.Text(i18n.get("lbl_ups_status"), weight=ft.FontWeight.BOLD),
                    ft.Text(i18n.get("val_ups_standby"))
                ]),
                ft.Divider(),
                ft.Row([
                    ft.Column([
                        ft.Text(i18n.get("lbl_load_shedding"), weight=ft.FontWeight.BOLD),
                        status_text
                    ], expand=True),
                    ft.Switch(value=False, active_color=ft.Colors.RED_400, on_change=on_load_shedding_change)
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
            ])
        ),
        col={"sm": 12, "md": 12, "xl": 12}
    )

    # Ensamblaje en grilla responsiva
    return ft.ResponsiveRow(
        controls=[
            water_card, 
            environment_card, 
            actuators_card, 
            organisms_card, 
            energy_card
        ],
        spacing=20,
        run_spacing=20
    )