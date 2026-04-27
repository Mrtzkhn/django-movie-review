from account.models import User

# List of user data with primary keys
users_data = [
    {"pk": 1, "first_name": "Admin", "last_name": "User", "email": "admin@example.com", "username": "admin_user", "is_admin": True, "is_staff": True, "is_superuser": True},
    {"pk": 2, "first_name": "John", "last_name": "Doe", "email": "john.doe@example.com", "username": "john_doe", "is_admin": False, "is_staff": False, "is_superuser": False},
    {"pk": 3, "first_name": "Jane", "last_name": "Doe", "email": "jane.doe@example.com", "username": "jane_doe", "is_admin": False, "is_staff": False, "is_superuser": False},
    {"pk": 4, "first_name": "Mike", "last_name": "Smith", "email": "mike.smith@example.com", "username": "mike_smith", "is_admin": False, "is_staff": False, "is_superuser": False},
    {"pk": 5, "first_name": "Emma", "last_name": "Watson", "email": "emma.watson@example.com", "username": "emma_watson", "is_admin": False, "is_staff": False, "is_superuser": False},
    {"pk": 6, "first_name": "Will", "last_name": "Smith", "email": "will.smith@example.com", "username": "will_smith", "is_admin": False, "is_staff": False, "is_superuser": False},
    {"pk": 7, "first_name": "Sara", "last_name": "Connor", "email": "sara.connor@example.com", "username": "sara_connor", "is_admin": False, "is_staff": False, "is_superuser": False},
    {"pk": 8, "first_name": "Tony", "last_name": "Stark", "email": "tony.stark@example.com", "username": "tony_stark", "is_admin": False, "is_staff": False, "is_superuser": False},
    {"pk": 9, "first_name": "Bruce", "last_name": "Wayne", "email": "bruce.wayne@example.com", "username": "bruce_wayne", "is_admin": False, "is_staff": False, "is_superuser": False},
    {"pk": 10, "first_name": "Clark", "last_name": "Kent", "email": "clark.kent@example.com", "username": "clark_kent", "is_admin": False, "is_staff": False, "is_superuser": False},
    {"pk": 11, "first_name": "Morteza", "last_name": "Khanbabaie", "email": "mr.khanbabaie@gmail.com", "username": "MKH", "is_admin": False, "is_staff": False, "is_superuser": False},
]

# Create users
for user_data in users_data:
    user = User(
        pk=user_data["pk"],
        first_name=user_data["first_name"],
        last_name=user_data["last_name"],
        email=user_data["email"],
        username=user_data["username"],
        is_staff=user_data["is_staff"],
        is_superuser=user_data["is_superuser"],
        is_admin=user_data["is_admin"],
    )
    user.set_password("1234")  # Hash the password
    user.save()

print("Users created successfully.")
