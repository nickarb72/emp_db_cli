from datetime import datetime, date
from typing import Optional, List


class Employee:
    """
    Represents an employee with personal information and database operations.
    """

    def __init__(self, full_name: str, birth_date: str, gender: str, db_manager: Optional['DatabaseManager'] = None):
        """
        Initialize Employee instance.

        Args:
            full_name: Full name in 'Lastname Firstname Middlename' format
            birth_date: Birth date in 'YYYY-MM-DD' format
            gender: Gender ('Male' or 'Female')
            db_manager: Database manager instance for DB operations
        """
        self.full_name = full_name
        self.birth_date = birth_date
        self.gender = gender
        self.db_manager = db_manager

    def set_db_manager(self, db_manager: 'DatabaseManager') -> None:
        """
        Set database manager for this employee.

        Args:
            db_manager: Database manager instance
        """
        self.db_manager = db_manager

    def save_to_db(self) -> None:
        """
        Save employee to database.
        Requires db_manager to be set via set_db_manager() or constructor.

        Raises:
            ValueError: If database manager is not set
        """
        if not self.db_manager:
            raise ValueError("Database manager is not set. Use set_db_manager() first.")

        self.db_manager.insert_employee(self)

    def calculate_age(self) -> int:
        """
        Calculate current age in full years.

        Returns:
            Age in full years
        """
        birth_date = datetime.strptime(self.birth_date, '%Y-%m-%d').date()
        today = date.today()
        age = today.year - birth_date.year

        if today.month < birth_date.month or (today.month == birth_date.month and today.day < birth_date.day):
            age -= 1

        return age

    def batch_save(self, employees: List['Employee']) -> None:
        """
        Save multiple employees to database in batch.

        Args:
            employees: List of Employee instances

        Raises:
            ValueError: If database manager is not set for employees
        """
        if not employees:
            return

        if not self.db_manager:
            raise ValueError("Database manager is not set for employees.")

        self.db_manager.bulk_insert_employees(employees)

    def __str__(self) -> str:
        """String representation of employee."""
        return f"{self.full_name} | {self.birth_date} | {self.gender} | {self.calculate_age()} years"

    def __repr__(self) -> str:
        """Official string representation."""
        return f"Employee('{self.full_name}', '{self.birth_date}', '{self.gender}')"
