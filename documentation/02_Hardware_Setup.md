Hardware Setup and Target Board Configuration
1. Hardware Used
Component	Specification
Development Board	Thundercomm RubikPi 3
SoC	Qualcomm QCS6490
RAM	8 GB
Storage	128 GB UFS
Host System	Ubuntu Linux Laptop
Network	Ethernet / Wi-Fi
Power Supply	Compatible RubikPi power adapter
2. Hardware Setup

The RubikPi 3 is used as the target Linux system.

The Ubuntu laptop acts as the host system responsible for executing automated validation tests.

The board is powered on and connected to the network to establish remote SSH communication.

3. Initial Board Verification

The following Linux commands were used to inspect the target:

bash
uname -a
python3 --version
nproc
free -h
df -h
ls /dev/

4. Initial Observation

The RubikPi successfully booted into Linux and responded to system inspection commands.

The target environment was accessible and ready for further software configuration and automation.