class Employee:
    def __init__(self, name, monthly_salary, days_worked):
        self.name = name
        self.monthly_salary = monthly_salary
        self.days_worked = days_worked

    def calculate_salary(self):
        actual_salary = (self.monthly_salary / 30) * self.days_worked
        return actual_salary