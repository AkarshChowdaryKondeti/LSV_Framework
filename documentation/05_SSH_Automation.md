SSH-Based Host-Target Automation
1. Objective

To establish automated communication between the Ubuntu host laptop and the RubikPi 3 target using Python Paramiko.

2. Implementation

A reusable SSH client class was developed in:

text
host/ssh_client.py


The SSH client provides the following functionality:

Establish SSH connections.
Authenticate using target username and password.
Execute Linux commands remotely.
Capture command output and errors.
Close SSH connections.
3. pytest Integration

A reusable pytest fixture was created in:

text
tests/conftest.py


The fixture manages the SSH connection lifecycle for the test session.

4. Implemented Test Cases

The following tests were created in:

text
tests/test_ssh.py

Test Case	Description
test_ssh_connection	Verifies remote command execution
test_remote_python_version	Retrieves target Python version
test_remote_kernel_version	Retrieves target kernel version
5. Execution Command
bash
pytest -v -s tests/test_ssh.py

6. Expected Results

The test suite should verify:

Successful SSH authentication.
Successful remote hostname retrieval.
Correct Python version detection.
Successful Linux kernel version retrieval.
7. Current Status

SSH automation implementation has been started.

Final test execution results will be recorded after successful execution of the pytest test suite.