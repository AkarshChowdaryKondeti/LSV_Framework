import paramiko

class SSHClient:

    def __init__(self, hostname, username, password):

        self.hostname = hostname
        self.username = username
        self.password = password
        self.client = None

    def connect(self):

        self.client = paramiko.SSHClient()

        # Load trusted host keys
        self.client.load_system_host_keys()

        try:

            self.client.connect(
                hostname=self.hostname,
                username=self.username,
                password=self.password,
                port=22,
                timeout=10,
                banner_timeout=15,
                auth_timeout=15,
                look_for_keys=False,
                allow_agent=False
            )

            print("SSH Connection Successful")

        except Exception as e:

            print("SSH Connection Failed:", str(e))

            self.client.close()
            self.client = None

            raise


    def execute_command(self, command):

        if self.client is None:
            raise RuntimeError("SSH connection is not established")

        stdin, stdout, stderr = self.client.exec_command(command)

        output = stdout.read().decode()
        error = stderr.read().decode()

        exit_status = stdout.channel.recv_exit_status()

        return output, error, exit_status

    def close(self):

        if self.client:

            self.client.close()
            self.client = None

            print("SSH Connection Closed")