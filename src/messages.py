"""Message templates for the bot."""


class Messages:
    """Message templates class."""

    START_MSG = "/pro"

    TXT_MSG = (
        "Hey <b>{user},"
        "\n\n`I'm Multi-Talented Robot. I Can Download Many Type of Links.`"
        "\n\nSend a TXT or HTML file :-</b>"
    )

    ERROR_MSG = (
        "<b>DL Failed ({no_of_files}) :-</b> "
        "\n\n<b>Name: </b>{file_name},\n<b>Link:</b> `{file_link}`"
        "\n\n<b>Error:</b> {error}"
    )

    SHOW_MSG = "<b>Downloading :- " "\n`{file_name}`\n\nLink :- `{file_link}`</b>"

    CMD_MSG_1 = (
        "`{txt}`\n\n**Total Links in File are :-** {no_of_links}"
        "\n\n**Send any Index From `[ 1 - {no_of_links} ]` :-**"
    )

    CMD_MSG_2 = "<b>Uploading :- </b> `{file_name}`"

    RESTART_MSG = "✅ HI Bhai log\n✅ PATH CLEARED"
