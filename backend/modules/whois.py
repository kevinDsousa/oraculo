import subprocess
import re
from ..core.exceptions import InvalidUsageError, ToolExecutionError

def get_whois_data(domain: str) -> str:
    """Performs a WHOIS lookup for a given domain.

    Args:
        domain: The domain name to look up.

    Raises:
        InvalidUsageError: If the domain format is invalid or the domain is not found.
        ToolExecutionError: If the whois command fails or is not installed.

    Returns:
        The raw WHOIS output as a string.
    """
    if not re.match(r"^[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", domain):
        raise InvalidUsageError("Invalid domain name format.")

    try:
        result = subprocess.run(
            ["whois", domain],
            capture_output=True,
            text=True,
            check=True,
            timeout=10
        )

        if "No match for" in result.stdout or "NOT FOUND" in result.stdout:
            raise InvalidUsageError(f"Domain not found: {domain}")

        return result.stdout

    except FileNotFoundError:
        raise ToolExecutionError("The 'whois' command is not installed or not in the system's PATH.")
    except subprocess.CalledProcessError as e:
        raise InvalidUsageError(f"Error executing whois for {domain}. It may not exist. Stderr: {e.stderr}, Stdout: {e.stdout}")
    except subprocess.TimeoutExpired:
        raise ToolExecutionError(f"The 'whois' command timed out for domain: {domain}")
    except Exception as e:
        raise ToolExecutionError(f"An unexpected error occurred while running whois: {str(e)}")
