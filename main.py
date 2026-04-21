class APIClient:
    def __init__(self, base_url, api_key):
        self.base_url = base_url
        self.api_key = api_key
        self.headers = {'Authorization': f'Bearer {api_key}'}

    def get(self, endpoint, params=None):
        import requests
        url = self.base_url + endpoint
        response = requests.get(url, headers=self.headers, params=params)
        return response.json()

    def post(self, endpoint, data):
        import requests
        import json
        url = self.base_url + endpoint
        response = requests.post(url, headers=self.headers, data=json.dumps(data))
        return response.json()

    def put(self, endpoint, data):
        import requests
        import json
        url = self.base_url + endpoint
        response = requests.put(url, headers=self.headers, data=json.dumps(data))
        return response.json()

    def delete(self, endpoint):
        import requests
        url = self.base_url + endpoint
        response = requests.delete(url, headers=self.headers)
        return response.json()

class ResourceManager:
    def __init__(self, client, resource_name):
        self.client = client
        self.resource_name = resource_name

    def list(self):
        endpoint = f'/{self.resource_name}'
        return self.client.get(endpoint)

    def create(self, data):
        endpoint = f'/{self.resource_name}'
        return self.client.post(endpoint, data)

    def retrieve(self, id):
        endpoint = f'/{self.resource_name}/{id}'
        return self.client.get(endpoint)

    def update(self, id, data):
        endpoint = f'/{self.resource_name}/{id}'
        return self.client.put(endpoint, data)

    def delete(self, id):
        endpoint = f'/{self.resource_name}/{id}'
        return self.client.delete(endpoint)

class User:
    def __init__(self, client):
        self.client = client
        self.resource_name = 'users'
        self.manager = ResourceManager(client, self.resource_name)

    def list_users(self):
        return self.manager.list()

    def create_user(self, data):
        return self.manager.create(data)

    def retrieve_user(self, id):
        return self.manager.retrieve(id)

    def update_user(self, id, data):
        return self.manager.update(id, data)

    def delete_user(self, id):
        return self.manager.delete(id)

class Product:
    def __init__(self, client):
        self.client = client
        self.resource_name = 'products'
        self.manager = ResourceManager(client, self.resource_name)

    def list_products(self):
        return self.manager.list()

    def create_product(self, data):
        return self.manager.create(data)

    def retrieve_product(self, id):
        return self.manager.retrieve(id)

    def update_product(self, id, data):
        return self.manager.update(id, data)

    def delete_product(self, id):
        return self.manager.delete(id)

client = APIClient('https://api.example.com', 'api_key')
user = User(client)
product = Product(client)

print(user.list_users())
print(product.list_products())

print(user.create_user({'name': 'John', 'email': 'john@example.com'}))
print(product.create_product({'name': 'Product 1', 'price': 10.99}))

print(user.retrieve_user(1))
print(product.retrieve_product(1))

print(user.update_user(1, {'name': 'Jane', 'email': 'jane@example.com'}))
print(product.update_product(1, {'name': 'Product 2', 'price': 9.99}))

print(user.delete_user(1))
print(product.delete_product(1))