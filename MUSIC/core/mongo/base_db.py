from .db_connection import get_collection

# This file serves as the central point for database access.
# By importing and exposing the get_collection function here, we can
# easily swap out the database backend in the future without refactoring
# the entire application. Just change the import in this file.

__all__ = ["get_collection"]
