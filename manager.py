from employee import Employee

class Manager(Employee):
    bonus_amount = 1200
    def __init__(self, name, monthly_salary, days_worked, num_subordinates):
        super().__init__(name, monthly_salary, days_worked, bonus_percentage = 0 )
        self._num_subordinates = num_subordinates

    def get_num_subordinates(self):
        return self._num_subordinates

    def num_subordinates(self, num_subordinates):
        return self._num_subordinates

    def generate_report(self):
        return f"Manager {self._name} manages {self._num_subordinates} employees."