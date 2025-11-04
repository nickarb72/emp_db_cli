from typing import List
from models import Employee
from database import DatabaseManager
from faker_generator import DataGenerator


class CLIHandler:
    """
    Handles command line interface operations for different modes.
    """

    def __init__(self):
        """Initialize CLI handler with database manager and data generator."""
        self.db_manager = DatabaseManager()
        self.data_generator = DataGenerator(self.db_manager)

    def handle_mode_1(self) -> None:
        """Handle mode 1: Create employees table."""
        print("Creating employees table...")
        self.db_manager.create_tables()

    def handle_mode_2(self, args: List[str]) -> None:
        """
        Handle mode 2: Create single employee record.

        Args:
            args: Command line arguments [full_name, birth_date, gender]
        """
        if len(args) < 3:
            print("Error: Mode 2 requires 3 arguments: full_name birth_date gender")
            return

        full_name, birth_date, gender = args[0], args[1], args[2]

        if gender not in ['Male', 'Female']:
            print("Error: Gender must be 'Male' or 'Female'")
            return

        employee = Employee(full_name, birth_date, gender, self.db_manager)

        employee.save_to_db()

        print(f"Employee created successfully: {employee}")

    def handle_mode_3(self) -> None:
        """Handle mode 3: Display all employees with unique name+date."""
        employees_data = self.db_manager.get_all_employees()

        if not employees_data:
            print("No employees found in database")
            return

        print("\nEmployee Directory:")
        print("-" * 57)
        print(f"{'Full Name':<30} {'Birth Date':<12} {'Gender':<8} {'Age':<4}")
        print("-" * 57)

        for full_name, birth_date, gender in employees_data:
            employee = Employee(full_name, birth_date, gender)
            age = employee.calculate_age()
            print(f"{full_name:<30} {birth_date:<12} {gender:<8} {age:<4}")

        print(f"\nTotal unique employees: {len(employees_data)}")

    def handle_mode_4(self) -> None:
        """Handle mode 4: Auto-populate with 1M + 100 specific records."""
        print("Starting auto-population...")

        all_employees = self.data_generator.generate_million_employees()

        print("Inserting 1,000,000 employees into database...")

        if all_employees:
            all_employees[0].batch_save(all_employees)
        else:
            print("No employees generated")
            return

        print("1,000,000 employees inserted successfully")

        print("Generating and inserting 100 male employees with last names starting with 'F'...")
        f_males = self.data_generator.generate_F_males(100)

        if f_males:
            f_males[0].batch_save(f_males)
        else:
            print("No F-males generated")

        print("Auto-population completed successfully")
        print(f"Total records inserted: {len(all_employees) + len(f_males)}")

    def handle_mode_5(self) -> None:
        """Handle mode 5: Measure query performance for male 'F' query."""
        print("Measuring query performance...")

        execution_time, len_result = self.db_manager.get_males_with_F()

        print(f"Query execution time: {execution_time:.4f} seconds")
        print(f"Number of records found: {len_result}")

    def handle_mode_6(self) -> None:
        """Handle mode 6: Optimize database and measure improvement."""
        print("Starting database optimization...")

        print("\nPerformance BEFORE optimization:")

        execution_time_before, len_result_before = self.db_manager.get_males_with_F()

        print(f"Execution time: {execution_time_before:.4f} seconds")
        print(f"Records found: {len_result_before}")

        self.db_manager.create_indexes()

        print("\nPerformance AFTER optimization:")

        execution_time_after, len_result_after = self.db_manager.get_males_with_F()

        print(f"Execution time: {execution_time_after:.4f} seconds")
        print(f"Records found: {len_result_after}")

        improvement = ((execution_time_before - execution_time_after) / execution_time_before) * 100
        print(f"\nPerformance improvement: {improvement:.1f}%")
