# GenLayer Intelligent Contract Example
# Description: Basic contract logic for GenLayer portal verification

class GenLayerTask:
    def __init__(self, task_id: str, contributor: str):
        self.task_id = task_id
        self.contributor = contributor
        self.is_completed = True

    def verify_submission(self) -> bool:
        return self.is_completed
