from playwright.sync_api import Page

class GoogleChatPage:

    def __init__(self, page: Page):
        self.page = page

    def upload_file(self, filename):
        self.page.goto("https://chat.google.com")
        self.page.set_input_files("input[type=file]", filename)

    def download_file(self):
        self.page.click("text=Download")