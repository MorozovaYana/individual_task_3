from employee import Employee

class Manager(Employee):
    bonus_amount = 1200
    def __init__(self, name, monthly_salary, days_worked, num_subordinates):
        super().__init__(name, monthly_salary, days_worked, bonus_percentage = 0 )
        self.num_subordinates = num_subordinates

    def generate_report(self):
        return f"Manager {self.name} manages {self.num_subordinates} employees."