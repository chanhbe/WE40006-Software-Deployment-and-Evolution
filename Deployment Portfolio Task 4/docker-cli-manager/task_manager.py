tasks = []

def add_task(task):
    tasks.append(task)

def list_tasks():
    return tasks

if __name__ == "__main__":
    print("Task Manager running inside Docker")
    
    add_task("Finish Docker Assignment")
    add_task("Push image to Docker Hub")
    
    print("Current Tasks:")
    for t in list_tasks():
        print("-", t)