import pytest

from tests.conftest import ssh_connection

def test_hostname(ssh_connection):

    output, error, status = ssh_connection.execute_command("hostname")


    print("Target Hostname:", output)

    assert error.strip() == ""
    assert output.strip() != ""


def test_kernel_architecture(ssh_connection):
    output, error, status = ssh_connection.execute_command("uname -m")

    print("Target Architecture:", output)

    assert error.strip() == ""
    assert output.strip() == "aarch64"


def test_cpu_core_count(ssh_connection):

    output, error, status = ssh_connection.execute_command("nproc")

    cpu_cores = int(output.strip())

    print("CPU Cores:", cpu_cores)

    assert error.strip() == ""
    assert cpu_cores > 0


def test_memory_information(ssh_connection):

    output, error, status = ssh_connection.execute_command("free -m")

    print("Memory Information:\n", output)

    assert error.strip() == ""
    assert "Mem:" in output


def test_root_filesystem(ssh_connection):

    output, error, status = ssh_connection.execute_command("df -h /")

    print("Root Filesystem Information:\n", output)

    assert error.strip() == ""
    assert "/" in output


def test_os_information(ssh_connection):

    output, error, status = ssh_connection.execute_command("cat /etc/os-release")


    print("Operating System Information:\n", output)

    assert error.strip() == ""
    assert "PRETTY_NAME" in output