import random
from locust import HttpUser, task, between
from faker import Faker

fake = Faker(["pt_BR"])


class FlaskAppUser(HttpUser):
    wait_time = between(1, 4)

    @task(3)
    def view_index(self):
        self.client.get("/")
    
    @task(2)
    def view_login_page(self):
        self.client.get("/client-login/login")

    @task(5)
    def search_products(self):
        def get_age():
            start = fake.random_int(1, 80)
            end = start + fake.random_int(1, 10)
            return f"{start}-{end}"

        def get_price():
            start = fake.random_int(1, 9000)
            end = start + fake.random_int(1, 500)
            return f"{start}-{end}"

        payload = {
            "age": random.choice(["1-25", "30-50", get_age()]),
            "price": random.choice(["0.1-50", "50-200", get_price()]),
            "gender": random.choice(["male", "female", "neutral"]),
        }
        self.client.post("/search-products", json=payload)

    @task(2)
    def get_postalcode(self):

        postal_code = random.choice([
            "16010-000", "16010-010",
            "16010-020", "16010-030",
            "16010-040", "16010-050",
            "16010-070", "16015-530",
            "16300-000", "16300-001",
            "16300-003", "16300-005",
            "16300-009", "16303-180",
            "16300-045", "16300-049",
            "16400-000", "16400-010",
            "16400-020", "16400-080",
            "16400-030", "16400-040",
            "16400-050", "16400-060",
            "16200-000", "16200-001",
            "16200-005", "16201-340",
            "16207-028", "16203-002",
            "16200-047", "16203-140",
            "16204-017", "16201-221",
        ])

        self.client.get(f"/postalcode/{postal_code}")

    @task(2)
    def check_payment_status(self):
        order_id = fake.random_int(1, 130)
        self.client.get(f"/check-payment-status/{order_id}")


"""
    @task(1)
    def order(self):
        payload = {
            "order": {
                "client_name": fake.name(),
                "client_phone": fake.cellphone_number(),
                "client_document": fake.cpf(),
                "client_address": fake.street_name(),
                "client_address_number": fake.building_number(),
            },
            "paymentType": "pix",
            "paymentInfo": {},
        }
        self.client.post("/order", json=payload)
"""
