class Employee:
    def __init__(self, name, monthly_salary, days_worked, bonus_percentage = 0 ):
        self.name = name
        self.monthly_salary = monthly_salary
        self.days_worked = days_worked
        self.bonus_percentage = bonus_percentage

    def calculate_salary(self):
        actual_salary = (self.monthly_salary / 30) * self.days_worked
        return actual_salary

    def calculate_bonus(self):
        salary = self.calculate_salary()
        bonus = (salary / 100) * self.bonus_percentage
        return bonus

    