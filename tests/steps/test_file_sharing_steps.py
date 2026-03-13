from pytest_bdd import scenarios, given, when, then, parsers
from pages import GoogleChatPage, SlackPage
from utils.download_utils import file_exists

scenarios("../features")

@given(parsers.parse('a document "{filename}" exists locally'))
def file_exists_locally(filename):
    assert file_exists(filename)


@when("user A uploads the file to Google Chat")
def upload_google_chat(page):
    GoogleChatPage(page).upload_file("test_message_app_12151420.docx")


@then("user A downloads the file from Google Chat")
def download_google_chat(page):
    GoogleChatPage(page).download_file()


@when(parsers.parse('{sender} uploads the file to Slack for {receiver}'))
def upload_slack(page, sender, receiver):
    SlackPage(page).upload_file(sender, receiver)


@then(parsers.parse('{receiver} downloads the file from Slack'))
def download_slack(page, receiver):
    SlackPage(page).download_file(receiver)