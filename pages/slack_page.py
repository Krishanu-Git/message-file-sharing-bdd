from playwright.sync_api import Page

class SlackPage:

    def __init__(self, page: Page):
        self.page = page

    def upload_file(self, sender, receiver):
        self.page.goto("https://slack.com")
        self.page.set_input_files("input[type=file]", "test_message_app_12151420_renamed.docx")

    def download_file(self, receiver):
        self.page.click("text=Download")