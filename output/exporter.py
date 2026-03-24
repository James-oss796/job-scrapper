import pandas as pd

def export_to_csv(jobs, filename="jobs.csv"):
    df = pd.DataFrame(jobs)
    df.to_csv(filename, index=False)
    print(f"Saved to {filename}")


def export_to_json(jobs, filename="jobs.json"):
    df = pd.DataFrame(jobs)
    df.to_json(filename, orient="records", indent=4)
    print(f"Saved to {filename}")