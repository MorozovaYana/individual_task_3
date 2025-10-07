from employee import Employee

class Manager(Employee):
    bonus_amount = 1200
    def __init__(self, name, monthly_salary, days_worked, num_subordinates, bonus_percentage):
        super().__init__(name, monthly_salary, days_worked, bonus_percentage = 0 )
        self._num_subordinates = num_subordinates

    def get_num_subordinates(self):
        return self._num_subordinates

    def set_num_subordinates(self, num):
        if num >= 0:
            self._num_subordinates = num
        else:
            print("The number of subordinates cannot be negative")


    def generate_report(self):
        return f"Manager {self._name} manages {self._num_subordinates} employees."

    def calculate_bonus(self):
        base_bonus = super().calculate_bonus()
        total_bonus = base_bonus + (self._num_subordinates * Manager.bonus_amount)
        return total_bonus