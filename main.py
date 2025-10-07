from employee import Employee
from manager import Manager

def main():
    emp1 = Employee("Yana Morozova", 30000, 20, 10)
    emp2 = Employee("Yurii Kotenko", 25000, 25, 5)
    emp3 = Employee("Julia Kolomys", 28000, 30, 8)

    mgr1 = Manager("Valeria Bogdanenko", 40000, 22, 5, 10)
    mgr2 = Manager("Irina Bondar", 45000, 30, 8, 15)

    # --- Додаємо до списку співробітників ---
    employees = [emp1, emp2, emp3, mgr1, mgr2]

    # --- Демонструємо розрахунки ---
    for person in employees:
        print("-----------------------")
        print(f"Name: {person.get_name()}")
        print(f"Salary: {person.calculate_salary():.2f} $")
        print(f"Bonus: {person.calculate_bonus():.2f} $")

        # Перевіряємо, чи це менеджер (для звіту)
        if isinstance(person, Manager):
            print(person.generate_report())

        print(f"Total amount: {person.calculate_salary() + person.calculate_bonus():.2f} $")

if __name__ == '__main__':
    main()