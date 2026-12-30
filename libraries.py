import random
import sys
import time
import requests


def main():
    # 1- sys.argv:
    if len(sys.argv) < 2:
        sys.exit("Usage: python3 week4_cs50p.py <your_name|target>")

    name = sys.argv[1].title()

    # 2- random:
    greetings = ["Welcome", "Hey there", "Greetings", "Hello"]
    greeting = random.choice(greetings)
    print(f"{greeting}, {name}!")

    # 3- time:
    print("Fetching a random joke for you in...", end=" ")
    for i in range(3, 0, -1):
        print(i, end="...", flush=True)
        time.sleep(1)
    print("\n")

    # 4- requests & JSON:
    response = requests.get("https://the_target.com")
    data = response.json()

    print(data["setup"])
    time.sleep(2)
    print(f"-> {data['punchline']}")


if __name__ == "__main__":
    main()
