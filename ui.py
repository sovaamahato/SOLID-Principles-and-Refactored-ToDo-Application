import datetime

class CommandLineUI:
    def __init__(self, controller):
        self.controller = controller

    def run(self):
        while True:
            self._print_menu()
            choice = input("Enter choice: ")

            if choice == "1":
                title = input("Enter task: ")
                date = input("Enter due date (YYYY-MM-DD): ")
                date_obj = datetime.datetime.strptime(date, "%Y-%m-%d")

                recurring = input("Recurring? (y/n): ")
                if recurring == "y":
                    interval = int(input("Interval days: "))
                    self.controller.add_task(title, date_obj, datetime.timedelta(days=interval))
                else:
                    self.controller.add_task(title, date_obj)

            elif choice == "2":
                print(f"\nTask list for {self.controller.task_list.owner}:")

                for i, task in enumerate(self.controller.view_tasks()):
                    print(i, task)

            elif choice == "3":
                try:
                    ix = int(input("Index to remove: "))
                    if not self.controller.remove_task(ix):
                        print("Invalid index")
                except ValueError:
                    print("Enter valid number")

            elif choice == "4":
                try:
                    ix = int(input("Index to complete: "))
                    if not self.controller.complete_task(ix):
                        print("Invalid index")
                except ValueError:
                    print("Enter valid number")

            elif choice == "5":
                path = input("File path: ")
                self.controller.load_tasks(path)

            elif choice == "6":
                path = input("Save path: ")
                self.controller.save_tasks(path)

            elif choice == "q":
                break

    def _print_menu(self):
        print("\nToDo Manager")
        print("1 Add Task")
        print("2 View Tasks")
        print("3 Remove Task")
        print("4 Complete Task")
        print("5 Import Tasks")
        print("6 Export Tasks")
        print("q Quit")