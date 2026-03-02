import flet as ft

def main(page: ft.Page):
    page.title = "Titulo"
    
    page.add(ft.Text(
        value="Crear un nuevo evento",
        size=24,
        color=ft.Colors.BLUE,
        weight=ft.FontWeight.BOLD,
        italic=False,
        text_align=ft.TextAlign.CENTER,
        max_lines=2,
        overflow=ft.TextOverflow.ELLIPSIS 
    ))
             
    
    page.add(ft.TextField(
    label="Evento",
    hint_text="Nombre del evento",
    value="",
    prefix_icon=ft.Icons.PERSON,
    error="Campo obligatorio",
    multiline=False,
    keyboard_type=ft.KeyboardType.TEXT,
    ))
    
ft.run(main)