from locust import HttpUser, task, between
import json

class WebTests1(HttpUser):
    wait_time = between(0,0.1)
    input_file = "./endpoints.json"
    def on_start(self):
        # on_start is called when a Locust start before any task is scheduled.
        pass

    def on_stop(self):
        # on_stop is called when the TaskSet is stopping
        pass


    @task(1)
    def testaURL1(self):
        try:
            with open(input_file, 'r') as f:
                json_data = json.load(f)
        except FileNotFoundError:
            print(f"File not found: {input_file}")
            return
        except json.JSONDecodeError:
            print(f"Invalid JSON in file: {input_file}")
            return

        response = self.client.get("/hello")
