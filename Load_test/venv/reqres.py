from locust import HttpUser, task, constant

class MyReqres(HttpUser):
    host = "https://reqres.in"
    wait_time = constant(1)

    headers = {
        "x-api-key": "free_user_3FAMIOLT3hrkgrKRKd14bBsJDBF",
        "Content-Type": "application/json"
    }

    @task
    def get_users(self):
        res = self.client.get(
            "/api/users?page=2",
            headers=self.headers
        )

        print("GET Status:", res.status_code)
        print(res.text)

    @task
    
    def get_user2(self):
        res =self.client.get("/api/collections/products/records"),
        headers =self.headers
    


    @task
    def create_user(self):
        payload = {
            "name": "Jane Doe",
            "email": "jane@example.com",
            "role": "admin"
        }

        res = self.client.post(
            "/api/test-suite/collections/users/records",
            json=payload,
            headers=self.headers
        )

        print("POST Status:", res.status_code)
        print(res.text)