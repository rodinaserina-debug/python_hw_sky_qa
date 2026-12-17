import requests


class ProjectsApi:

    def __init__(self, url, login, password, name):
        self.url = url
        self.login = login
        self.password = password
        self.name = name
        self._api_key = None  # забронировали место для ключа

    # получить список компании, чтобы в ответ пришел
    # ID компании (нужен для получения ключа)
    def get_id_company(self):
        creds = {
            'login': self.login,
            'password': self.password,
            'name': self.name
        }
        resp = requests.post(self.url + '/api-v2/auth/companies',
                             json=creds)
        return resp.json()["content"][0]["id"]

    # для дальнейших запросов нужно получить ключ, используя ID компании,
    # логин и пароль от аккаунта в "Yougile"
    def get_key(self, company_id):
        creds = {
            'login': self.login,
            'password': self.password,
            'companyId': company_id
        }
        resp = requests.post(self.url + "/api-v2/auth/keys", json=creds)
        return resp.json()["key"]

    # заголовки и ключ в одном месте
    def get_headers_requests(self):
        # при первом запросе в бронь кладем ключ
        # при втором уже ключ есть - берем его
        if self._api_key is None:
            company_id = self.get_id_company()
            self._api_key = self.get_key(company_id)
        return {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self._api_key}"
        }

    # POST-запрос на создание проекта
    def create_projects(self, title):
        body = {"title": title}
        resp = requests.post(f"{self.url}/api-v2/projects",
                             json=body,
                             headers=self.get_headers_requests())
        return resp

    # GET-запрос на получение проекта по ID проекта
    def get_project_id(self, id_project):
        resp = requests.get(f"{self.url}/api-v2/projects/{id_project}",
                            headers=self.get_headers_requests())
        return resp

    # PUT-запрос на изменение проекта (удаление)
    def delete_project(self, bool_value, id_project):
        body = {"deleted": bool_value}
        resp = requests.put(f"{self.url}/api-v2/projects/{id_project}",
                            json=body,
                            headers=self.get_headers_requests())
        return resp
