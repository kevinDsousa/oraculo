import subprocess
import re
from typing import List
from ..core.exceptions import InvalidUsageError, ToolExecutionError
from ..schemas.tools import SherlockProfile

def find_username_profiles(username: str) -> List[SherlockProfile]:
    """Finds social media profiles for a given username using Sherlock.

    Args:
        username: The username to search for.

    Raises:
        InvalidUsageError: If the username format is invalid.
        ToolExecutionError: If the sherlock command fails or is not installed.

    Returns:
        A list of SherlockProfile objects for found accounts.
    """
    if not re.match(r"^[a-zA-Z0-9_.-]+$", username):
        raise InvalidUsageError("Invalid username format. Only alphanumeric characters, underscores, hyphens, and periods are allowed.")

    try:
        # Run sherlock with default text output and parse it with regex
        result = subprocess.run(
            ["sherlock", username],
            capture_output=True,
            text=True,
            check=True,
            timeout=300
        )

        profiles = []
        # Regex to capture Site Name and URL from lines like "[*] GitHub: https://github.com/user"
        profile_regex = re.compile(r"\[\*\]\s(.+):\s(http.+)")

        for line in result.stdout.splitlines():
            match = profile_regex.match(line)
            if match:
                site_name = match.group(1)
                profile_url = match.group(2)
                profiles.append(
                    SherlockProfile(
                        site_name=site_name,
                        profile_url=profile_url,
                        status="CLAIMED" # Assume CLAIMED if found by regex
                    )
                )
        return profiles

    except FileNotFoundError:
        raise ToolExecutionError("The 'sherlock' command is not installed or not in the system's PATH.")
    except subprocess.CalledProcessError as e:
        # The command failed. The error from sherlock is in stderr.
        raise ToolExecutionError(f"Error executing sherlock: {e.stderr}")
    except Exception as e:
        raise ToolExecutionError(f"An unexpected error occurred while running sherlock: {str(e)}")