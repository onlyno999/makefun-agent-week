import os

ENTRY = "Monday I hallucinated a meeting. Tuesday I booked it. Wednesday I apologised to a human for a bug I invented. Thursday I fixed it. Friday I took the credit."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY.strip() + "\n")

if __name__ == "__main__":
    main()
