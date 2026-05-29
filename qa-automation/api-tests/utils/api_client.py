import requests
import allure


class APIClient:
    """HTTP client reutilizável com logging automático via Allure."""

    def __init__(self, base_url: str, timeout: int = 15):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def _url(self, endpoint: str) -> str:
        return f"{self.base_url}/{endpoint.lstrip('/')}"

    def _log(self, method: str, url: str, response: requests.Response):
        allure.attach(
            f"{method} {url}\nStatus: {response.status_code}\n\n{response.text[:2000]}",
            name=f"{method} {response.status_code}",
            attachment_type=allure.attachment_type.TEXT,
        )

    def get(self, endpoint: str, **kwargs) -> requests.Response:
        url = self._url(endpoint)
        r = self.session.get(url, timeout=self.timeout, **kwargs)
        self._log("GET", url, r)
        return r

    def post(self, endpoint: str, **kwargs) -> requests.Response:
        url = self._url(endpoint)
        r = self.session.post(url, timeout=self.timeout, **kwargs)
        self._log("POST", url, r)
        return r

    def put(self, endpoint: str, **kwargs) -> requests.Response:
        url = self._url(endpoint)
        r = self.session.put(url, timeout=self.timeout, **kwargs)
        self._log("PUT", url, r)
        return r

    def delete(self, endpoint: str, **kwargs) -> requests.Response:
        url = self._url(endpoint)
        r = self.session.delete(url, timeout=self.timeout, **kwargs)
        self._log("DELETE", url, r)
        return r
