from textual.app import App, ComposeResult
from textual.widgets import Button, Static
from textual.containers import Grid
import subprocess as sub
import sys
import random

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
        new_game =  Button("New Game", id = "newgame")
        yield new_game
        continue_button = Button("Continue", id = "continue")
        yield continue_button
        return_to_launcher_button = Button("Return to Launcher", id = "returntolauncher")
        yield return_to_launcher_button

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "newgame":
            self.exit()
        elif event.button.id == "continue":
            def on_mount(self) -> None:
                self.new_game.styles.display = "none"
                self.continue_button.styles.display = "none"
                self.return_to_launcher_button.styles.display = "none"
                yield Static("Select a save file to continue:", id = "selectsavefile")
                yield Button("Save File 1", id = "savefile1")
                yield Button("Save File 2", id = "savefile2")
                yield Button("Save File 3", id = "savefile3")
        elif event.button.id == "returntolauncher":
            self.exit()
            sub.run([sys.executable, "launcher.py"])

class Incremental_Game(App):
    money: int = 0
    money_lemonade: int = 10
    income_started: bool = False
    upgrades_mounted: bool = False
    coffee_machine_mounted: bool = False
    even_more_sugar_mounted: bool = False

    CSS = """
    #top_menu {
        grid-size: 1 2;
        grid-columns: 1fr 1fr;
        grid-rows: auto auto;
    }
    #buttons {
        grid-size: 7 5;
        grid-columns: 1fr 1fr 1fr 1fr 1fr 1fr 1fr;
        grid-rows: auto;
    }
    """
    def compose(self) -> ComposeResult:
        with Grid(id="top_menu"):
            yield Static("Incremental Game", id="gameheader")
            yield Static(f"Your money: ${self.money}", id="money")
        with Grid(id="buttons"):
            yield Static()
            yield Static()
            yield Static()
            yield Button("Lemonade Stand", id="lemonade_stand")
            yield Static()
            yield Static()
            yield Static()
            yield Static()
            yield Static()
            yield Static()
            yield Static()
            yield Static()
            yield Static()
            yield Static()
    async def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "lemonade_stand":
            self.money += self.money_lemonade
            self.query_one("#money", Static).update(f"Your money: ${self.money}")
            if not self.upgrades_mounted:
                await self.query_one("#buttons", Grid).mount(
                    Static(),
                    Static(),
                    Button("More Sugar", id="more_sugar"),
                    Static(),
                    Button("Hire Workers", id="hire_workers"),
                    Static(),
                    Static(),
                    Static(),
                    Static(),
                    Static(),
                    Static(),
                    Static(),
                    Static(),
                    Static()
                )
                self.upgrades_mounted = True
        elif event.button.id == "more_sugar" and self.money >= 10:
            self.money -= 10
            self.query_one("#money", Static).update(f"Your money: ${self.money}")
            self.money_lemonade = 2
            event.button.disabled = True
            if not self.coffee_machine_mounted:
                await self.query_one("#buttons", Grid).mount(
                    Static(),
                    Button("Even More Sugar", id="even_more_sugar"),
                    Static(),
                    Static(),
                    Static(),
                )
                self.even_more_sugar_mounted = True
            else:
                sugar = self.query_one("#even_more_sugar_placeholder", Static)
                buttons = self.query_one("#buttons", Grid)
                await buttons.mount(
                    Button("Even More Sugar", id="even_more_sugar"),
                    before=sugar,
                )
                await sugar.remove()
                self.even_more_sugar_mounted = True
        elif event.button.id == "hire_workers" and self.money >= 50:
            self.money -= 50
            self.query_one("#money", Static).update(f"Your money: ${self.money}")
            self.income_started = True
            self.set_interval(5, self._earn_money)
            event.button.disabled = True
            if not self.even_more_sugar_mounted:
                await self.query_one("#buttons", Grid).mount(
                    Static(),
                    Static(id="even_more_sugar_placeholder"),
                    Static(),
                    Static(),
                    Static(),
                    Button("Hire More Workers", id="hire_more_workers"),
                    Static()
                )
                self.coffee_machine_mounted = True
            else:
                await self.query_one("#buttons", Grid).mount(
                    Button("Hire More Workers", id="hire_more_workers"),
                    Static()
                )
                self.coffee_machine_mounted = True

        elif event.button.id == "even_more_sugar" and self.money >= 40:
            self.money -= 40
            self.query_one("#money", Static).update(f"Your money: ${self.money}")
            self.money_lemonade = 4
            event.button.disabled = True

        elif event.button.id == "hire_more_workers":
            self.money -= 100
            self.query_one("#money", Static).update(f"Your money: ${self.money}")
            self.income_started = True
            self.set_interval(2.5, self._earn_money)
            event.button.disabled = True

    def _earn_money(self) -> None:
        self.money += 1
        self.query_one("#money", Static).update(f"Your money: ${self.money}")

if __name__ == "__main__":
    incremental_game = IncrementalStart()
    incremental_game.run()
    incremental_game = Incremental_Game()
    incremental_game.run()
    