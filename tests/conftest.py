import os 
import pytest

from host.ssh_client import SSHClient

@pytest.fixture(scope="session")
def ssh_connection():

    hostname = os.environ.get("BOARD_IP")
    username = os.environ.get("BOARD_USER")
    password = os.environ.get("BOARD_PASSWORD")

    # Validate Jenkins environment variables
    if not all([hostname, username, password]):

        pytest.fail(
            "Rubik Pi credentials or IP address are not configured"
        )

    ssh = SSHClient(
        hostname=hostname,
        username=username,
        password=password
    )

    # Establish SSH connection
    ssh.connect()

    try:

        yield ssh

    finally:

        # Close SSH connection after all tests
        ssh.close()