import pandas as pd
import re
from google.colab import files

# Upload the input CSV file
uploaded = files.upload()

# Read the study materials
df = pd.read_csv("experiment_13_study_materials.csv")


def tokenize(text):
    """Convert text into a set of lowercase words."""
    return set(re.findall(r"[a-zA-Z]+", str(text).lower()))


def retrieve_material(query):
    """Find the study material with the most matching query words."""
    query_words = tokenize(query)
    scores = []

    for _, row in df.iterrows():
        searchable_text = " ".join([
            str(row["Topic"]),
            str(row["Concept"]),
            str(row["Explanation"]),
            str(row["Keywords"])
        ])

        material_words = tokenize(searchable_text)
        score = len(query_words & material_words) / max(len(query_words), 1)
        scores.append(score)

    if not scores or max(scores) == 0:
        return None, 0

    best_index = scores.index(max(scores))
    return df.iloc[best_index], scores[best_index]


def study_assistant(query):
    material, score = retrieve_material(query)

    if material is None:
        print("No matching material found. Try another concept.")
        return

    print("\n----- PERSONALIZED STUDY NOTES -----")
    print("Topic       :", material["Topic"])
    print("Concept     :", material["Concept"])
    print("Explanation :", material["Explanation"])
    print("Match score :", round(score * 100, 2), "%")

    print("\n----- QUICK QUIZ -----")
    print("Question    :", material["Quiz_Question"])
    print("Difficulty  :", material["Difficulty"])
    print("Answer      :", material["Answer"])


print("Available concepts:", ", ".join(df["Concept"].astype(str).tolist()))

query = input("\nEnter a topic or concept to study: ")
study_assistant(query)

print("\nStudy assistant session completed.")
print(
    "Note: Matching is based on CSV keyword overlap, "
    "not a live Generative AI model."
)

OUTPUT:
Available concepts: Functions, Lists, Machine Learning, Neural Networks, Data Cleaning, Data Visualization

Enter a topic or concept to study: Neural Networks

----- PERSONALIZED STUDY NOTES -----
Topic       : Artificial Intelligence
Concept     : Neural Networks
Explanation : A neural network is a computational model inspired by connected neurons. It contains layers of nodes that learn patterns through training.
Match score : 100.0 %

----- QUICK QUIZ -----
Question    : What are the basic units in a neural network commonly called?
Difficulty  : Medium
Answer      : Nodes or neurons

Study assistant session completed.
Note: Matching is based on CSV keyword overlap, not a live Generative AI model.
