import random
import string


DEPARTMENTS = [
    "Engineering",
    "HR",
    "Finance",
    "Sales",
    "Operations",
]


def random_string(length=6):
    return "".join(
        random.choices(
            string.ascii_letters,
            k=length
        )
    )


def generate_employee():
    suffix = random.randint(1000, 9999)

    name = f"Employee {suffix}"

    return {
        "name": name,
        "email": f"employee{suffix}@test.com",
        "phone": f"9{random.randint(100000000, 999999999)}",
        "department": random.choice(DEPARTMENTS),
    }