import json
from urllib.request import urlopen
from urllib.error import HTTPError, URLError


class HistoryClient:
    def __init__(self, base_url="http://127.0.0.1:8083"):
        self.base_url = base_url.rstrip("/")

    def _get(self, path):
        url = f"{self.base_url}{path}"

        try:
            with urlopen(url, timeout=5) as response:
                return json.loads(response.read().decode("utf-8"))

        except HTTPError as error:
            raise RuntimeError(
                f"History API returned HTTP {error.code}: {url}"
            )

        except URLError as error:
            raise RuntimeError(
                f"Could not connect to History API: {error.reason}"
            )

    def get_resident(self, resident_ref):
        return self._get(f"/residents/{resident_ref}")

    def get_household(self, resident_ref):
        return self._get(f"/residents/{resident_ref}/household")

    def get_events(self, resident_ref):
        return self._get(f"/residents/{resident_ref}/events")