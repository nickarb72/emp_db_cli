import sqlite3
import time
from contextlib import contextmanager
from typing import List, Tuple, Iterator
from config import DB_PATH


class DatabaseManager:
    """
    Manages database connections and operations.
    """

    def __init__(self, db_path: str = DB_PATH):
        """
        Initialize database manager.

        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path

    @contextmanager
    def _get_cursor(self, commit: bool = False) -> Iterator[sqlite3.Cursor]:
        """
        Context manager for database cursor handling.

        Args:
            commit: Whether to commit changes (for INSERT/UPDATE/DELETE)

        Yields:
            SQLite cursor object
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            yield cursor
            if commit:
                conn.commit()
        except Exception:
            if commit:
                conn.rollback()
            raise
        finally:
            conn.close()

    def _execute_query(self, query: str, params: Tuple = ()) -> List[Tuple]:
        """
        Execute SELECT query and return results.

        Args:
            query: SQL query string
            params: Query parameters

        Returns:
            List of result tuples
        """
        with self._get_cursor(commit=False) as cursor:
            cursor.execute(query, params)
            return cursor.fetchall()

    def _execute_command(self, query: str, params: Tuple = ()) -> None:
        """
        Execute INSERT/UPDATE/DELETE command.

        Args:
            query: SQL command string
            params: Command parameters
        """
        with self._get_cursor(commit=True) as cursor:
            cursor.execute(query, params)

    def create_tables(self) -> None:
        """
        Create employees table if it doesn't exist.
        """
        self._execute_command('''
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                birth_date TEXT NOT NULL,
                gender TEXT NOT NULL
            )
        ''')

        print("Employees table created successfully")

    def insert_employee(self, employee: 'Employee') -> None:
        """
        Insert single employee into database.

        Args:
            employee: Employee instance to insert
        """
        self._execute_command('''
            INSERT INTO employees (full_name, birth_date, gender)
            VALUES (?, ?, ?)
        ''', (employee.full_name, employee.birth_date, employee.gender))

    def bulk_insert_employees(self, employees: List['Employee']) -> None:
        """
        Insert multiple employees efficiently.

        Args:
            employees: List of Employee instances
        """
        data = [(emp.full_name, emp.birth_date, emp.gender) for emp in employees]

        with self._get_cursor(commit=True) as cursor:
            cursor.execute("BEGIN TRANSACTION")
            cursor.execute("DROP INDEX IF EXISTS idx_gender_first_letter")
            cursor.executemany('''
                INSERT INTO employees (full_name, birth_date, gender)
                VALUES (?, ?, ?)
            ''', data)

    def get_all_employees(self) -> List[Tuple]:
        """
        Retrieve all employees from database.

        Returns:
            List of employee tuples
        """
        return self._execute_query('''
            SELECT full_name, birth_date, gender 
            FROM employees 
            GROUP BY full_name, birth_date
            ORDER BY full_name
        ''')

    def get_males_with_F(self) -> tuple:
        """
        Get male employees with last names starting with 'F'.

        Returns:
            List of employee tuples matching criteria
        """
        start_time = time.time()

        employees = self._execute_query('''
            SELECT gender, full_name FROM employees 
            WHERE gender = 'Male' AND substr(full_name, 1, 1) = 'F'
        ''')

        end_time = time.time()
        execution_time = end_time - start_time

        return execution_time, len(employees)

    def create_indexes(self) -> None:
        """
        Create indexes for performance optimization.
        """
        self._execute_command('''
            CREATE INDEX IF NOT EXISTS idx_gender_first_letter 
            ON employees(gender, substr(full_name, 1, 1))
        ''')

        print("Performance indexes created successfully")
