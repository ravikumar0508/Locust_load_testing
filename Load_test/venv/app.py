import locust
from locust import User, task


class myfirstclass(User):
    
    @task
    def launch(self):
        print ("Launching the Url")
        
    @task
    def search(self):
        print("searching")

    


