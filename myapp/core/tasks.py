from celery import shared_task
import time

@shared_task
def heavy_task_1():
    print("Heavy Task 1 started")
    time.sleep(10)
    print("Heavy Task 1 completed")
    return "Task 1 Done"

@shared_task
def heavy_task_2():
    print("Heavy Task 2 started")
    time.sleep(15)
    print("Heavy Task 2 completed")
    return "Task 2 Done"

@shared_task
def sample_task(message):
    print(f"Sample task triggered: {message}")
    return f"Message logged: {message}"

