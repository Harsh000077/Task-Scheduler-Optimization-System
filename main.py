import heapq
from datetime import datetime
from tabulate import tabulate
import csv

class Task:
    def __init__(self, name, priority, deadline, exec_time, profit):
        self.name = name
        self.priority = priority
        self.deadline = deadline
        self.exec_time = exec_time
        self.profit = profit

    def __lt__(self, other):
        # Higher priority first
        return self.priority > other.priority


class Scheduler:
    def __init__(self):
        self.tasks = []
        self.heap = []
        self.schedule = []
        self.current_time = 0
        self.total_profit = 0
        self.missed = []

    def add_task(self, task):
        self.tasks.append(task)

    def build_heap(self):
        for task in self.tasks:
            heapq.heappush(self.heap, task)

    def schedule_tasks(self):
        while self.heap:
            task = heapq.heappop(self.heap)

            self.current_time += task.exec_time

            if self.current_time <= task.deadline:
                self.schedule.append(task)
                self.total_profit += task.profit
            else:
                self.missed.append(task)

    def show_report(self):
        print("\n=== OPTIMIZED SCHEDULE ===")
        table = []
        for t in self.schedule:
            table.append([t.name, t.priority, t.deadline, t.exec_time, t.profit])

        print(tabulate(table, headers=["Task", "Priority", "Deadline", "Time", "Profit"]))

        print("\n=== MISSED TASKS ===")
        for t in self.missed:
            print(t.name)

        print("\nTotal Profit:", self.total_profit)

    def export_csv(self):
        with open("outputs/schedule_report.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Task", "Priority", "Deadline", "Time", "Profit"])
            for t in self.schedule:
                writer.writerow([t.name, t.priority, t.deadline, t.exec_time, t.profit])


def sample_data():
    return [
        Task("A", 5, 10, 3, 100),
        Task("B", 3, 8, 2, 50),
        Task("C", 4, 7, 4, 70),
        Task("D", 2, 5, 1, 30),
        Task("E", 1, 6, 2, 20),
    ]


if __name__ == "__main__":
    scheduler = Scheduler()

    for task in sample_data():
        scheduler.add_task(task)

    scheduler.build_heap()
    scheduler.schedule_tasks()
    scheduler.show_report()
    scheduler.export_csv()