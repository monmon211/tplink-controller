import requests
from requests.auth import HTTPDigestAuth, HTTPBasicAuth
from requests.exceptions import RequestException


class TPLinkRouter:

    def __init__(self, ip, username, password):

        self.base_url = f"http://{ip.strip()}"
        self.username = username
        self.password = password

        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0",
            "Referer": self.base_url
        })

    def connect(self):

        auth_methods = [
            HTTPDigestAuth(self.username, self.password),
            HTTPBasicAuth(self.username, self.password)
        ]

        for auth in auth_methods:

            self.session.auth = auth

            try:
                response = self.session.get(
                    f"{self.base_url}/userRpm/StatusRpm.htm",
                    timeout=8
                )

                if response.status_code == 200:
                    if "login" not in response.url.lower():
                        return True

            except RequestException:
                continue

        return False

    def get_status(self):

        try:

            if not self.connect():
                return False, "Authentication failed or router unavailable."

            response = self.session.get(
                f"{self.base_url}/userRpm/StatusRpm.htm",
                timeout=8
            )

            if response.status_code == 200:
                return True, "Router is reachable!"

            return False, f"HTTP Error: {response.status_code}"

        except RequestException as e:

            return False, str(e)

    def reboot(self):

        try:

            if not self.connect():
                return False, "Authentication failed."

            response = self.session.get(
                f"{self.base_url}/userRpm/SysRebootRpm.htm",
                params={"Reboot": "Reboot"},
                timeout=8
            )

            if response.status_code == 200:
                return True, "Reboot request submitted."

            return False, f"HTTP Error: {response.status_code}"

        except requests.exceptions.ConnectionError:

            # The router may disconnect after accepting the reboot.
            return True, "Connection lost. Reboot may have started."

        except RequestException as e:

            return False, str(e)