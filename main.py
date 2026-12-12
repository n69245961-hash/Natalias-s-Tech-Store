import flet as ft

from frontend.store_page import main


if __name__ == "__main__":
    ft.run(
        main,
        name="natalias-tech-store",
        view=ft.AppView.WEB_BROWSER,
        assets_dir="assets",
    )
