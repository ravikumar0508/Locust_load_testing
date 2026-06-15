import locust
from locust import User, task , constant


class myfirstclass(User):
    
    weight = 2
    wait_time =constant(1)
    
    @task
    def launch(self):
        print ("Launching the Url")
        
    @task
    def search(self):
        print("searching")
        
        
class Mysecond_test(User):
    
    weight = 2
    wait_time =constant(1)
    
    @task
    def launch(self):
        print ("Launching the Url2")
        
    @task
    def search(self):
        print("searching2")

    


