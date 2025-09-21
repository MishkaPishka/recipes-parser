import logging
from config import load_config

# Load the configuration settings
cfg = load_config()


def setup_logger(name=__name__):
    """
    Sets up and returns a logger instance with a specified name.

    The logger is configured with a log level based on the `LOG_LEVEL`
    setting from the loaded configuration. If no handlers are attached
    to the logger, a `StreamHandler` is added with a specific log format.

    Args:
        name (str): The name of the logger. Defaults to the module's `__name__`.

    Returns:
        logging.Logger: A configured logger instance.
    """
    # Retrieve the log level from the configuration, defaulting to INFO if invalid
    level = getattr(logging, cfg.LOG_LEVEL.upper(), logging.INFO)

    # Get or create a logger with the specified name
    logger = logging.getLogger(name)

    # Add a StreamHandler if the logger has no handlers
    if not logger.handlers:
        handler = logging.StreamHandler()
        fmt = "%(asctime)s %(levelname)s %(name)s: %(message)s"
        handler.setFormatter(logging.Formatter(fmt))
        logger.addHandler(handler)

    # Set the logger's level
    logger.setLevel(level)

    return logger

