import requests
from requests.adapters import HTTPAdapter, Retry
from typing import Tuple
from config import load_config
from logger import setup_logger

# Set up a logger for the HTTP client
logger = setup_logger("http_client")
# Load configuration settings (e.g., retries, user agent, timeout)
cfg = load_config()


class RequestsHttpClient:
    """
    HTTP client implementation using the `requests` library.

    This class provides a robust HTTP client with retry logic, custom headers,
    and error handling for making HTTP GET requests.
    """

    def __init__(self):
        """
        Initialize the HTTP client.

        Sets up a `requests.Session` object with retry logic and custom headers.
        The retry mechanism retries requests for specific HTTP status codes and
        applies a backoff factor to avoid overwhelming the server.
        """
        self.session = requests.Session()
        retries = Retry(
            total=cfg.RETRIES,  # Total number of retries
            backoff_factor=0.5,  # Backoff factor for retries
            status_forcelist=[429, 500, 502, 503, 504]  # HTTP status codes to retry
        )
        # Mount the retry logic to HTTPS connections
        self.session.mount("https://", HTTPAdapter(max_retries=retries))
        # Update session headers with a custom User-Agent
        self.session.headers.update({"User-Agent": cfg.USER_AGENT})

    def get(self, url: str) -> Tuple[int, str]:
        """
        Perform an HTTP GET request.

        Args:
            url (str): The URL to send the GET request to.

        Returns:
            Tuple[int, str]: A tuple containing the HTTP status code and the response body.

        Raises:
            requests.exceptions.RequestException: If an error occurs during the request.
        """
        try:
            # Send the GET request with a timeout
            resp = self.session.get(url, timeout=cfg.HTTP_TIMEOUT)
            # Raise an HTTPError if the response contains an HTTP error status code
            resp.raise_for_status()
            return resp.status_code, resp.text
        except requests.exceptions.RequestException as e:
            # Log the error and re-raise the exception
            logger.error("HTTP GET failed for %s: %s", url, e)
            raise
