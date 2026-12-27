from kivy.app import App
from kivy.clock import Clock
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty
from kivy.utils import platform

from threading import Thread

from router_manager import TPLinkRouter


KV = """

<RouterUI>:

    orientation: "vertical"
    padding: 20
    spacing: 15

    canvas.before:
        Color:
            rgba: 0.06, 0.09, 0.15, 1
        Rectangle:
            pos: self.pos
            size: self.size

    Label:
        text: "TP-Link Controller"
        font_size: "25sp"
        bold: True
        color: 0.2, 0.65, 1, 1
        size_hint_y: 0.15

    Label:
        text: "TL-WR740N V6"
        font_size: "16sp"
        color: 0.8, 0.85, 0.9, 1
        size_hint_y: 0.08

    TextInput:
        id: router_ip
        text: "192.168.1.1"
        hint_text: "Router IP Address"
        multiline: False
        size_hint_y: 0.1

    TextInput:
        id: username
        text: "admin"
        hint_text: "Username"
        multiline: False
        size_hint_y: 0.1

    TextInput:
        id: password
        hint_text: "Password"
        password: True
        multiline: False
        size_hint_y: 0.1

    Button:
        text: "CHECK ROUTER STATUS"
        background_color: 0.05, 0.45, 0.8, 1
        size_hint_y: 0.13
        on_press: root.check_status()

    Button:
        text: "REBOOT ROUTER"
        background_color: 0.85, 0.15, 0.15, 1
        size_hint_y: 0.13
        on_press: root.reboot_router()

    Label:
        id: status
        text: root.status
        color: 0.3, 0.9, 0.5, 1
        font_size: "15sp"
        size_hint_y: 0.2

    Label:
        text: "Local Network Controller"
        color: 0.5, 0.5, 0.5, 1
        font_size: "11sp"
        size_hint_y: 0.06


"""


class RouterUI(BoxLayout):

    status = StringProperty("Status: Ready")

    def get_router(self):

        return TPLinkRouter(
            self.ids.router_ip.text,
            self.ids.username.text,
            self.ids.password.text
        )

    def run_task(self, operation):

        self.status = "Connecting to router..."

        def task():

            try:
                router = self.get_router()

                success, message = operation(router)

                Clock.schedule_once(
                    lambda dt: self.update_status(success, message)
                )

            except Exception as e:

                Clock.schedule_once(
                    lambda dt: self.update_status(False, str(e))
                )

        Thread(target=task, daemon=True).start()

    def update_status(self, success, message):

        self.status = message

    def check_status(self):

        self.run_task(
            lambda router: router.get_status()
        )

    def reboot_router(self):

        self.run_task(
            lambda router: router.reboot()
        )


class TPLinkApp(App):

    def build(self):

        Builder.load_string(KV)

        return RouterUI()


if __name__ == "__main__":

    TPLinkApp().run()