import pandas as pd
from pathlib import Path
results = []
for i in range(20):
    results.append({
        "question_id": i + 1,
        "question": "",
        "generated_sql": "",
        "execution_status": "Not Tested",
        "accuracy": "Not Evaluated"
    })
df = pd.DataFrame(results)
output_path = Path(__file__).parent / "test_results.csv"
df.to_csv(output_path, index=False)
print("Test results file created:", output_path)
print("Total test cases:", len(df))
