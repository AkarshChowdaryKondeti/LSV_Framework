import pytest
from host.ssh_client import SSHClient


@pytest.fixture(scope="session")
def ssh_connection():

    ssh = SSHClient(
        hostname="10.42.0.142",
        username="hashtag",
        password="12345"
    )

    ssh.connect()

    yield ssh

    ssh.close()
