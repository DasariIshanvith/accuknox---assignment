
import requests
import pandas as pd
import matplotlib.pyplot as plt


def fetch_students():
    url = "https://databasesample.com/mock/university-sample-database/exam_results?_expand=student&_expand=exam"

    response = requests.get(url, timeout=20)
    response.raise_for_status()

    data = response.json()

    if not isinstance(data, list) or not data:
        raise ValueError("No exam results received from API.")

    return pd.DataFrame(data)


def analyze_students(df):
    df["score"] = pd.to_numeric(df["score"], errors="coerce")
    df = df.dropna(subset=["score"]).copy()

    df["student_name"] = df["student"].apply(
        lambda x: x.get("name", f"Student {x.get('id')}")
        if isinstance(x, dict) else "Unknown"
    )

    student_averages = (
        df.groupby("student_name")["score"]
        .mean()
        .reset_index(name="average_score")
    )

    overall_average = df["score"].mean()

    return student_averages, overall_average


def create_chart(df):
    plt.figure(figsize=(12, 6))

    plt.bar(df["student_name"], df["average_score"])

    plt.title("Student Test Score Analysis")
    plt.xlabel("Students")
    plt.ylabel("Average Test Score")
    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()
    plt.savefig("student_scores_chart.png")
    plt.close()

    print("Chart saved successfully.")


if __name__ == "__main__":
    results = fetch_students()

    print("Exam records retrieved:", len(results))

    students, class_average = analyze_students(results)

    print("\nStudent averages:")
    print(students.head(15).to_string(index=False))

    print("\nOverall class average:", round(class_average, 2))

    create_chart(students)
