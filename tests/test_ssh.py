def test_ssh_connection(ssh_connection):

    output, error, status = ssh_connection.execute_command(
        "hostname"
    )

    print("Target Hostname:", output)

    assert status == 0
    assert error.strip() == ""
    assert output.strip() != ""


def test_remote_python_version(ssh_connection):

    output, error, status = ssh_connection.execute_command(
        "python3 --version"
    )

    print("Target Python:", output)

    assert status == 0
    assert "Python 3.12" in output


def test_remote_kernel_version(ssh_connection):

    output, error, status = ssh_connection.execute_command(
        "uname -r"
    )

    print("Target Kernel:", output)

    assert status == 0
    assert error.strip() == ""
    assert output.strip() != ""