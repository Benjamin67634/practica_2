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
             
    txt_evento = ft.TextField(value="a", text_align=ft.TextAlign.START, width = 100, icon=ft.Icons.EMOJI_EMOTIONS)
    def evento(e):
        txt_evento.value =str(txt_evento.value)
    
        
    page.add(
        ft.Row(
            [
                ft.Button(content="dea", on_click=evento),
                txt_evento,
            ],
            alignment=ft.MainAxisAlignment.START   
        )
    )
    
ft.run(main)