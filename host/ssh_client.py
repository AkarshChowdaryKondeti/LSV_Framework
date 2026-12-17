import paramiko


class SSHClient:

    def __init__(self, hostname, username, password):

        self.hostname = hostname
        self.username = username
        self.password = password
        self.client = None

    def connect(self):

        self.client = paramiko.SSHClient()

        self.client.load_system_host_keys()

        self.client.connect(
            hostname=self.hostname,
            username=self.username,
            password=self.password,
            timeout=10,
            look_for_keys=False,
            allow_agent=False
        )

        print("SSH Connection Successful")

    def execute_command(self, command):

        stdin, stdout, stderr = self.client.exec_command(command)

        output = stdout.read().decode()
        error = stderr.read().decode()

        return output, error

    def close(self):

        if self.client:
            self.client.close()
            print("SSH Connection Closed")
