import csv
from schedule_item import ScheduleItem
from search_trees import BSTMap
from search_trees import AVLTreeMap


class Schedule:

    def __init__(self, use_avl=False):

        if use_avl:
            self._storage = AVLTreeMap()
        else:
            self._storage = BSTMap()

    def add(self, item):
        self._storage.insert(item.key(), item)

    def search(self, key):
        return self._storage.search(key)

    def load_csv(self, filename):

        with open(filename, newline='', encoding='utf-8') as file:

            reader = csv.DictReader(file)

            for row in reader:

                values = list(row.values())

                item = ScheduleItem(
                    values[0],
                    values[1],
                    values[2],
                    values[3],
                    values[4],
                    values[5]
                )

                self.add(item)

    def display_all(self):

        for key, item in self._storage.inorder_items():
            print(item)

    def search_subject(self, subject):

        found = False

        for key, item in self._storage.inorder_items():

            if item.subject.lower() == subject.lower():
                print(item)
                found = True

        if not found:
            print("No courses found.")

    def search_catalog(self, catalog):

        found = False

        for key, item in self._storage.inorder_items():

            if item.catalog.lower() == catalog.lower():
                print(item)
                found = True

        if not found:
            print("No courses found.")

    def search_instructor(self, instructor):

        found = False

        for key, item in self._storage.inorder_items():

            if instructor.lower() in item.instructor.lower():
                print(item)
                found = True

        if not found:
            print("No courses found.")

    def height(self):
        return self._storage.height()