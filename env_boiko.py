import os

def main():
    env_value = os.getenv("BOIKO_VAR")
    if env_value:
        print(f"Зчитане значення системної змінної BOIKO_VAR: {env_value}")
    else:
        print("Повідомлення: Системна змінна BOIKO_VAR відсутня або не задана!")

if __name__ == "__main__":
    main()