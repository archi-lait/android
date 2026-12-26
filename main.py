import random
import flet as ft


def main(page: ft.Page):
  # Выравниваем кнопку по центру экрана
  page.vertical_alignment = ft.MainAxisAlignment.CENTER
  page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
  page.bgcolor = "white"

  colors = ["red", "green", "blue", "yellow", "purple", "orange", "pink"]

  def change_color(e):
    page.bgcolor = random.choice(colors)
    page.update()

  btn = ft.Button("Сменить цвет", on_click=change_color)
  page.add(btn)


ft.run(main)
