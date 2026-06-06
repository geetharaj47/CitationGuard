import json

from detector import detect_citation

with open("test_cases.json", "r") as f:
    test_cases = json.load(f)

results = []

correct = 0

for case in test_cases:

    prediction = detect_citation(case["text"])

    predicted_flag = prediction.get("flag", False)

    expected_flag = case["expected"]

    if predicted_flag == expected_flag:
        correct += 1

    results.append(
        {
            "id": case["id"],
            "text": case["text"],
            "expected": expected_flag,
            "predicted": predicted_flag,
            "risk_level": prediction.get("risk_level"),
            "citation_type": prediction.get("citation_type"),
            "reason": prediction.get("reason")
        }
    )

accuracy = correct / len(test_cases)

summary = {
    "accuracy": accuracy,
    "total_cases": len(test_cases),
    "correct_predictions": correct,
    "results": results
}

with open("results.json", "w") as f:
    json.dump(summary, f, indent=4)

print(f"\nAccuracy: {accuracy:.2%}")
print(f"Correct: {correct}/{len(test_cases)}")