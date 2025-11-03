# Decorator for access control based on role
def role_required(role):
    def decorator(func):
        def wrapper(user_role, *args, **kwargs):
            if user_role != role:
                raise PermissionError(f"Access Denied: {role} role required")
            return func(user_role, *args, **kwargs)
        return wrapper
    return decorator

# Example function
@role_required("admin")
def delete_user(user_role, username):
    return f"User {username} has been deleted."

# Test with different roles
try:
    print(delete_user("admin", "john_doe"))  # Allowed
    print(delete_user("guest", "john_doe"))  # Denied
except PermissionError as e:
    print(e)
