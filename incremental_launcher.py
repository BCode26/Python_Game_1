from textual.app import App, ComposeResult
from textual.widgets import Button, Static

class IncrementalStart(App):
    selected_file: int | None = None

    def compose(self) -> ComposeResult:
        yield Static("-----    |   |    |-----", id = "thetop")
        yield Static("  |      |---|    |---", id = "thecenter")
        yield Static("  |      |   |    |-----", id = "thebottom")
        yield Static(r"-----   |\  |   /---   |\   |-----   |\  /|   |-----   |\  |   -----     /\     |", id = "incrementaltop")
        yield Static(r"  |     | \ |   |      |/   |---     | \/ |   |---     | \ |     |      /--\    |", id = "incrementalcenter")
        yield Static(r"-----   |  \|   \---   |\   |-----   |    |   |-----   |  \|     |     /    \   -----", id = "incrementalbottom")
        yield Static(r"/-----   /\     |\  /|   |-----", id = "gametop")
        yield Static(r"|  -|   /--\    | \/ |   |---", id = "gamecenter")
        yield Static(r"\---/  /    \   |    |   |-----", id = "gamebottom")
        yield Button("New Game", id = "newgame")
        yield Button("Continue", id = "continue")
        yield Button("Return to Launcher", id = "returntolauncher")
        yield Static("Select a save file to continue:", id = "selectsavefile")
        yield Button("Save File 1", id = "savefile1")
        yield Button("Save File 2", id = "savefile2")
        yield Button("Save File 3", id = "savefile3")

    def on_mount(self) -> None:
        self.query_one("#selectsavefile", Static).display = False
        for save_id in ("savefile1", "savefile2", "savefile3"):
            self.query_one(f"#{save_id}", Button).display = False

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "newgame":
            self.exit()
        elif event.button.id == "continue":
            for menu_id in ("newgame", "continue", "returntolauncher"):
                self.query_one(f"#{menu_id}", Button).display = False
            self.query_one("#selectsavefile", Static).display = True
            for save_id in ("savefile1", "savefile2", "savefile3"):
                self.query_one(f"#{save_id}", Button).display = True
        elif event.button.id in ("savefile1", "savefile2", "savefile3"):
            self.selected_file = int(event.button.id[-1])
            self.exit()
        elif event.button.id == "returntolauncher":
            self.exit()

if __name__ == "__main__":
    incremental_game = IncrementalStart()
    incremental_game.run()
    if incremental_game.selected_file is not None:
        print(f"Selected save file {incremental_game.selected_file}")