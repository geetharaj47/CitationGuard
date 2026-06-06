from detector import detect_citation

sample = """
According to the International Quantum Ethics Board,
AI systems reduce legal costs by 78%.
"""

result = detect_citation(sample)

print("\nFINAL RESULT:\n")
print(result)