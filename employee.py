class Employee:
    def __init__(self, name, monthly_salary, days_worked, bonus_percentage = 0 ):
        self._name = name
        self._monthly_salary = monthly_salary
        self._days_worked = days_worked
        self._bonus_percentage = bonus_percentage

    def get_name(self):
        return self._name

    def get_monthly_salary(self):
        return self._monthly_salary

    def get_days_worked(self):
        return self._days_worked

    def get_bonus_percentage(self):
        return self._bonus_percentage

    # --- Сетери ---
    def set_name(self, name):
        self._name = name

    def calculate_salary(self):
        actual_salary = (self._monthly_salary / 30) * self._days_worked
        return actual_salary

    def calculate_bonus(self):
        salary = self.calculate_salary()
        bonus = (salary / 100) * self._bonus_percentage
        return bonus

