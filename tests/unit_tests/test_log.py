from gridiron_pug_bot.log import LOG_HANDLER_ID


def test_logger() -> None:
    assert LOG_HANDLER_ID is not None
