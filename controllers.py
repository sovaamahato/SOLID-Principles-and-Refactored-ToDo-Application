from tasklist import TaskList
from factory import TaskFactory
from dao import TaskCsvDAO

class TaskManagerController:
    def __init__(self, owner):
        self.task_list = TaskList(owner)

    def add_task(self, title, date, interval=None):
        if interval:
            task = TaskFactory.create_task(title, date, interval=interval)
        else:
            task = TaskFactory.create_task(title, date)
        self.task_list.add_task(task)

    def remove_task(self, ix):
        if self.task_list.check_task_index(ix):
            self.task_list.remove_task(ix)
            return True
        return False

    def complete_task(self, ix):
        if self.task_list.check_task_index(ix):
            self.task_list.get_task(ix).mark_completed()
            return True
        return False

    def view_tasks(self):
        return self.task_list.tasks

    def load_tasks(self, path):
        dao = TaskCsvDAO(path)
        tasks = dao.get_all_tasks()
        for task in tasks:
            self.task_list.add_task(task)

    def save_tasks(self, path):
        dao = TaskCsvDAO(path)
        dao.save_all_tasks(self.task_list.tasks)