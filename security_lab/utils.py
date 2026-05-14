from django.db import connection
from typing import List, Tuple


def get_books_by_author_safe(author_name: str) -> List[Tuple]:
    """Executes a safe parameterized SQL query to prevent SQL Injection"""
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM library_book WHERE author = %s", [author_name])
        return cursor.fetchall()
    