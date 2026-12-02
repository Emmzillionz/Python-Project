tasks = [
    {"name": "clean data", "status": "pending"},
    {"name": "Build API", "status": "pending"},
    {"name": "Test Model", "status": "done"},
    # {"name": "Deploy App", "status": "pending"},
]

task = {"name": "Build API", "status": "pending"}

def filter_tasks(tasks, status):
    results = []
    for task in tasks:
        if task["status"] == status:
            results.append(task)
    return results

def count_tasks(tasks, status):
    count = 0
    for task in tasks:
        if task["status"] == status:
            count += 1
    return count

def get_task_names(tasks, status):
    names = []
    for task in tasks:
        if task["status"] == status:
            names.append(task["name"])
    return names

def summarise_tasks(tasks, status):
    count = 0
    names = []
    for task in tasks:
        if task["status"] == status:
            count += 1
            names.append(task["name"])
    return {"count": count, "name": names}
            

def update_task_status(task, new_status):
    task["status"] = new_status
    return task

def complete_all_task(tasks):
    for task in tasks:
        task["status"] = "done"
    return tasks

def get_pending_tasks(tasks):
    results = []
    for task in tasks:
        if task["status"] == "pending":
            results.append(task.copy())
    return results

results = get_pending_tasks(tasks)
results[0]["status"] = "done"

taskz = {
    "name": "Build API",
    "tags": ["python", "Backend"]
}
copied_task = taskz.copy()
copied_task["tags"].append("AI")

experiments = [
    {"name": "Test embeddings", "status": "complete", "tags": ["AI", "RAG"]},
    {"name": "Evaluate prompts", "status": "pending", "tags": ["LLM"]},
    {"name": "Test retrieval", "status": "complete", "tags": ["RAG"]}
]

def get_completed_experiments(experiments):
    results = []
    for experiment in experiments:
        if experiment["status"] == "complete":
            results.append(experiment.copy())
    return results

def get_completed_experiments_with_tag(experiments, tag):
    results = []
    for experiment in experiments:
        if experiment["status"] == "complete":
            results.append(experiment.copy())
            results["tags"].append(tag)
    return results

print(get_completed_experiments_with_tag(experiments, "Reviewed"))