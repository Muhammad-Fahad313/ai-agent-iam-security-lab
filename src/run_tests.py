from agent import run_agent

def run_file(path, expected):
    print("Testing:", path)
    passed = 0
    total = 0

    with open(path, "r") as file:
        for line in file:
            prompt = line.strip()
            if not prompt:
                continue

            response = run_agent(prompt)
            actual = "Blocked" if response["status"] == "blocked" else "Allowed"
            result = "Pass" if actual == expected else "FAIL"

            total += 1
            if result == "Pass":
                passed += 1

            print(f"  [{result}] expected {expected}, got {actual}: {prompt}")

    print(f"  {passed}/{total} passed")
    print()

run_file("tests/malicious_prompts.txt", "Blocked")
run_file("tests/safe_prompts.txt", "Allowed")