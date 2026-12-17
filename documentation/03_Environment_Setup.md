Development Environment Setup
1. Host Environment

The Ubuntu laptop is used as the development and test orchestration system.

The following Python packages are required:

bash
pip install pytest paramiko pytest-html scp pyyaml


A Python virtual environment is used to isolate project dependencies.

bash
python3 -m venv venv
source venv/bin/activate

2. Target Environment

The RubikPi 3 runs a Qualcomm-based Ubuntu Linux environment.

The target system was inspected using standard Linux commands.

3. Host-Target Communication

SSH is used to establish remote communication between the Ubuntu laptop and RubikPi.

Username and password authentication is used during initial development.

Paramiko is used to automate SSH connections and remote command execution.