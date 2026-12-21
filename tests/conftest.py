import os
import pytest
from host.ssh_client import SSHClient


@pytest.fixture(scope="session")
def ssh_connection():

    hostname = os.environ.get("BOARD_IP")
    username = os.environ.get("BOARD_USER")
    password = os.environ.get("BOARD_PASSWORD")

    if not all([hostname, username, password]):
        pytest.fail("Rubik Pi connection details are not configured")

    ssh = SSHClient(
        hostname=hostname,
        username=username,
        password=password
    )

    ssh.connect()

    yield ssh

    ssh.close()
