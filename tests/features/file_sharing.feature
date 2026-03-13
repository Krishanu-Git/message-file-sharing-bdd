Feature: Cross platform file sharing

  Scenario: Upload and download file via Google Chat
    Given a document "test_message_app_12151420.docx" exists locally
    When user A uploads the file to Google Chat
    Then user A downloads the file from Google Chat

  Scenario Outline: Slack file transfer
    Given file "test_message_app_12151420_renamed.docx" exists locally
    When <sender> uploads the file to Slack for <receiver>
    Then <receiver> downloads the file from Slack

    Examples:
      | sender | receiver |
      | user A | user B |
      | user B | user C |