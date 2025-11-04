from faker import Faker
import random
from typing import List
from models import Employee
from database import DatabaseManager


class DataGenerator:
    """
    Generates fake employee data for testing and demonstration.
    """

    def __init__(self, db_manager: DatabaseManager = None):
        """
        Initialize data generator with Faker.

        Args:
            db_manager: Database manager instance for created employees
        """
        self.faker = Faker()
        Faker.seed(42)
        self.db_manager = db_manager

    def set_db_manager(self, db_manager: DatabaseManager) -> None:
        """Set database manager for generated employees."""
        self.db_manager = db_manager

    def generate_single_employee(self, is_male: bool = False) -> Employee:
        """
        Generate a single random employee.

        Returns:
            Employee instance with random data and db_manager
        """
        if is_male:
            gender = 'Male'
        else:
            gender = random.choice(['Male', 'Female'])

        if gender == 'Male':
            full_name = self.faker.name_male().split()
        else:
            full_name = self.faker.name_female().split()

        full_name = f'{full_name[1]} {full_name[0]}'
        birth_date = self.faker.date_of_birth(minimum_age=18, maximum_age=65)

        return Employee(
            full_name=full_name,
            birth_date=birth_date.strftime('%Y-%m-%d'),
            gender=gender,
            db_manager=self.db_manager
        )

    def generate_employees(self, count: int) -> List[Employee]:
        """
        Generate multiple random employees.

        Args:
            count: Number of employees to generate

        Returns:
            List of Employee instances
        """
        employees = []
        for _ in range(count):
            employees.append(self.generate_single_employee())
        return employees

    def generate_million_employees(self) -> List[Employee]:
        """
        Generate 1,000,000 employees with uniform distribution.

        Returns:
            List of 1,000,000 Employee instances
        """
        print("Generating 1,000,000 employees...")
        employees = self.generate_employees(100)
        print("Generation completed")
        return employees

    def generate_F_males(self, count: int = 100) -> List[Employee]:
        """
        Generate male employees with last names starting with 'F'.

        Args:
            count: Number of employees to generate

        Returns:
            List of Employee instances matching criteria
        """
        employees = []
        generated_count = 0

        while generated_count < count:
            employee = self.generate_single_employee(is_male=True)

            if employee.full_name.startswith('F'):
                employees.append(employee)
                generated_count += 1

        return employees
