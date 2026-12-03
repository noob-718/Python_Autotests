import requests

TIMEOUT = 15


class ProjectsApi:
    """Клиент для работы с проектами Yougile (аналог PageObject для API)."""

    def __init__(self, base_url, token):
        self.base_url = base_url.rstrip("/")
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        }

    def create(self, payload):
        return requests.post(
            f"{self.base_url}/projects",
            json=payload,
            headers=self.headers,
            timeout=TIMEOUT,
        )

    def update(self, project_id, payload):
        return requests.put(
            f"{self.base_url}/projects/{project_id}",
            json=payload,
            headers=self.headers,
            timeout=TIMEOUT,
        )

    def get(self, project_id):
        return requests.get(
            f"{self.base_url}/projects/{project_id}",
            headers=self.headers,
            timeout=TIMEOUT,
        )
