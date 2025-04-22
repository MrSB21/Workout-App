# This file allows the seed package to be run as a script using 'python -m app.seed'
from . import seed_database

if __name__ == "__main__":
    print("Starting database seeding via __main__.py...")
    seed_database()
    print("Database seeding finished.")