from datetime import datetime, timedelta
import json

class Goal:
    def __init__(self, name, target_amount, category, status="активна"):
       
        if not name.strip():
            raise ValueError("Название цели не может быть пустым")
        if target_amount <= 0:
            raise ValueError("Итоговая сумма должна быть положительной")

        self.name = name.strip()
        self.target_amount = target_amount
        self.current_balance = 0
        self.category = category
        self.status = status
        self.creation_date = datetime.now()
        self.completion_date = None
        self.reminders = []  
        self.contribution_history = []  

    def increase_balance(self, amount):
        """Увеличение баланса цели с проверкой на превышение итоговой суммы"""
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")
        new_balance = self.current_balance + amount
        if new_balance >= self.target_amount:
            self.current_balance = self.target_amount
            self._mark_as_completed()
            print(f"Цель '{self.name}' достигнута!")
        else:
            self.current_balance = new_balance
        
        self.contribution_history.append({
            'amount': amount,
            'date': datetime.now().isoformat()
        })

    def decrease_balance(self, amount):
        """Уменьшение баланса цели с проверкой на отрицательность"""
        if amount <= 0:
            raise ValueError("Сумма списания должна быть положительной")
        if self.current_balance - amount < 0:
            self.current_balance = 0
            print("Баланс не может быть отрицательным. Установлен в 0.")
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

    def add_reminder(self, reminder_date, message="Напоминание о цели"):
        """Добавление напоминания"""
        if reminder_date < self.creation_date:
            raise ValueError("Дата напоминания не может быть раньше даты создания цели")
        self.reminders.append({
            'date': reminder_date.isoformat(),
            'message': message,
            'sent': False
        })

    def check_reminders(self):
        """Проверка активных напоминаний на сегодня"""
        today = datetime.now().date()
        active_reminders = []
        for reminder in self.reminders:
            reminder_date = datetime.fromisoformat(reminder['date']).date()
            if reminder_date == today and not reminder['sent']:
                active_reminders.append(reminder['message'])
                reminder['sent'] = True
        return active_reminders

    def estimate_completion_date(self):
        """Оценка даты завершения цели на основе истории пополнений"""
        if not self.contribution_history or self.status == "выполнена":
            return "Цель уже выполнена или нет данных для оценки"

        
        if len(self.contribution_history) < 2:
           
            avg_amount = self.contribution_history[0]['amount']
            avg_period_days = 30
        else:
            first_date = datetime.fromisoformat(self.contribution_history[0]['date'])
            last_date = datetime.fromisoformat(self.contribution_history[-1]['date'])
            total_days = (last_date - first_date).days
            total_amount = sum(c['amount'] for c in self.contribution_history)
            avg_amount = total_amount / len(self.contribution_history)
            avg_period_days = total_days / (len(self.contribution_history) - 1)

        remaining_amount = self.target_amount - self.current_balance
        if avg_amount <= 0 or avg_period_days <= 0:
            return "Недостаточно данных для оценки"

        # Количество периодов для достижения цели
        periods_needed = remaining_amount / avg_amount
        estimated_days = periods_needed * avg_period_days
        completion_date = datetime.now() + timedelta(days=estimated_days)

        return completion_date.strftime('%d.%m.%Y')

    def to_dict(self):
        """Преобразование объекта в словарь для сохранения в JSON"""
        return {
            'name': self.name,
            'target_amount': self.target_amount,
            'current_balance': self.current_balance,
            'category': self.category,
            'status': self.status,
            'creation_date': self.creation_date.isoformat(),
            'completion_date': self.completion_date.isoformat() if self.completion_date else None,
            'reminders': self.reminders,
            'contribution_history': self.contribution_history
        }

    @classmethod
    def from_dict(cls, data):
        """Создание объекта из словаря (при загрузке из JSON)"""
        goal = cls(
            name=data['name'],
            target_amount=data['target_amount'],
            category=data['category'],
            status=data['status']
        )
        goal.current_balance = data['current_balance']
        goal.creation_date = datetime.fromisoformat(data['creation_date'])
        if data['completion_date']:
            goal.completion_date = datetime.fromisoformat(data['completion_date'])
        goal.reminders = data['reminders']
        goal.contribution_history = data['contribution_history']
        return goal

    def __str__(self):
        progress = self.get_progress_percentage()
        completion_info = ""
        if self.completion_date:
            completion_info = f"\nДата достижения: {self.completion_date.strftime('%d.%m.%Y')}"
        estimated_date = self.estimate_completion_date()
        return (f"Цель: {self.name}\n"
                f"Категория: {self.category}\n"
                f"Статус: {self.status}\n"
                f"Баланс: {self.current_balance}/{self.target_amount} руб.\n"
                f"Прогресс: {progress:.2f}%\n"
                f"Дата создания: {self.creation_date.strftime('%d.%m.%Y')}{completion_info}\n"
                f"Оценочная дата завершения: {estimated_date}\n")

