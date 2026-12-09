
import pandas as pd

# Load sample submission
submission = pd.read_csv("data/sample-solution.csv")

# Zero-count baseline predictions
submission["vehicles"] = 0
submission["people"] = 0

# Save predictions
submission.to_csv("submission.csv", index=False)

print("Submission created successfully!")
print(submission.head())
print("Total predictions:", len(submission))
