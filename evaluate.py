
from studymate import ask_studymate


tests = [
    {
        "question": "What is RAG?",
        "expected": "Retrieval-Augmented Generation",
    },
    {
        "question": "What is supervised learning?",
        "expected": "labeled examples",
    },
    {
        "question": "What is unsupervised learning?",
        "expected": "without labeled answers",
    },
    {
        "question": "Who created Python?",
        "expected": "do not contain enough information",
    },
]


passed = 0

for test in tests:
    print(f"\nQuestion: {test['question']}")

    _, answer = ask_studymate(test["question"])
    print(f"Answer: {answer}")

    if test["expected"].lower() in answer.lower():
        print("Result: PASS")
        passed += 1
    else:
        print(f"Result: FAIL — expected '{test['expected']}'")

print(f"\nFinal score: {passed}/{len(tests)} tests passed")
