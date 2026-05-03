import json
import os
from datetime import datetime

DATA_FILE = "goals_data.json"

class Goal:
    def __init__(self, name, target_amount, category, status="активна"):
        self.name = name
        self.target_amount = target_amount
        self.current_balance = 0
        self.category = category
        self.status = status
        self.creation_date = datetime.now()
        self.completion_date = None

    def increase_balance(self, amount):
        """Увеличение баланса цели"""
        if amount < 0:
            raise ValueError("Сумма должна быть положительной")
        new_balance = self.current_balance + amount
        if new_balance > self.target_amount:
            print(f"Предупреждение: баланс превысит целевую сумму. Устанавливаем баланс = целевой сумме.")
            self.current_balance = self.target_amount
            self._mark_as_completed()
        else:
            self.current_balance = new_balance

    def decrease_balance(self, amount):
        """Уменьшение баланса цели"""
        if amount < 0:
            raise ValueError("Сумма должна быть положительной")
        if self.current_balance - amount < 0:
            print("Предупреждение: баланс не может быть отрицательным. Устанавливаем баланс = 0.")
            self.current_balance = 0
        else:
            self.current_balance -= amount

    def get_progress_percentage(self):
        """Вычисление процента выполнения цели"""
        if self.target_amount == 0:
            return 0
        return (self.current_balance / self.target_amount) * 100

    def _mark_as_completed(self):
        """Помечаем цель как выполненную и устанавливаем дату завершения"""
        self.status = "выполнена"
        self.completion_date = datetime.now()

    def get_time_remaining(self, monthly_savings):
        """Оценка времени до достижения цели при ежемесячных накоплениях"""
        remaining = self.target_amount - self.current_balance
        if monthly_savings <= 0 or remaining <= 0:
            return "Цель уже достигнута или ежемесячные накопления ≤ 0"
        months = remaining / monthly_savings
        years = months // 12
        months_remaining = months % 12
        return f"При ежемесячных накоплениях {monthly_savings} руб. цель будет достигнута через {int(years)} лет и {int(months_remaining)} месяцев"

    def __str__(self):
        progress = self.get_progress_percentage()
        completion_info = ""
        if self.completion_date:
            completion_info = f"\nДата достижения: {self.completion_date.strftime('%d.%m.%Y')}"
        return (f"Цель: {self.name}\n"
                f"Категория: {self.category}\n"
                f"Статус: {self.status}\n"
                f"Баланс: {self.current_balance}/{self.target_amount} руб.\n"
                f"Прогресс: {progress:.2f}%\n"
                f"Дата создания: {self.creation_date.strftime('%d.%m.%Y')}{completion_info}\n")
class GoalManager:
    def __init__(self):
        self.goals = []
        self.categories = ["Работа", "Здоровье", "Образование", "Путешествия", "Другое"]

    def add_goal(self, name, target_amount, category):
        """Добавление новой цели"""
        if category not in self.categories:
            raise ValueError(f"Неверная категория. Доступные категории: {', '.join(self.categories)}")
        goal = Goal(name, target_amount, category)
        self.goals.append(goal)
        print(f"Цель '{name}' успешно добавлена!")

    def remove_goal(self, goal_name):
        """Удаление цели по названию"""
        for goal in self.goals:
            if goal.name == goal_name:
                self.goals.remove(goal)
                print(f"Цель '{goal_name}' успешно удалена!")
                return
        print(f"Цель '{goal_name}' не найдена.")

    def find_goal(self, goal_name):
        """Поиск цели по названию"""
        for goal in self.goals:
            if goal.name == goal_name:
                return goal
        return None

    def list_goals(self, category=None, status=None):
        """Просмотр целей с фильтрацией"""
        filtered_goals = self.goals
        if category:
            filtered_goals = [g for g in filtered_goals if g.category == category]
        if status:
            filtered_goals = [g for g in filtered_goals if g.status == status]
        if not filtered_goals:
            print("Цели не найдены.")
        else:
            for goal in filtered_goals:
                print(goal)

    def update_goal_balance(self, goal_name, amount, operation="increase"):
        """Обновление баланса цели"""
        goal = self.find_goal(goal_name)
        if goal:
            try:
                if operation == "increase":
                    goal.increase_balance(amount)
                elif operation == "decrease":
                    goal.decrease_balance(amount)
                else:
                    raise ValueError("Операция должна быть 'increase' или 'decrease'")
                print(f"Баланс цели '{goal_name}' обновлён.")
            except ValueError as e:
                print(f"Ошибка: {e}")
        else:
            print(f"Цель '{goal_name}' не найдена.")

manager = GoalManager()


manager.add_goal("Новый ноутбук", 50000, "Работа")
manager.add_goal("Отпуск в Турции", 100000, "Путешествия")
manager.add_goal("Курсы английского", 30000, "Образование")


print("\nВсе цели:")
manager.list_goals()


manager.update_goal_balance("Новый ноутбук", 20000)
manager.update_goal_balance("Отпуск в Турции", 50000)


print("\nЦели после пополнения:")
manager.list_goals()


manager.update_goal_balance("Курсы английского", 30000)

print("\nПосле достижения цели:")
manager.list_goals(status="выполнена")


manager.remove_goal("Новый ноутбук")
print("\nПосле удаления:")
manager.list_goals()

  




