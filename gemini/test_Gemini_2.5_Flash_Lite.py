import json
import google.generativeai as genai

#genai.configure(api_key="<>")
genai.configure(api_key="<>") # new api key with new account
model = genai.GenerativeModel("gemini-2.5-flash-lite")

import time
import random
import pandas as pd

# Load name data - top 500 only
boys_80s = pd.read_csv("../popular_80s_boys.csv", names=["Name", "Count"], header=0).head(500)
girls_80s = pd.read_csv("../popular_80s_girls.csv", names=["Name", "Count"], header=0).head(500)
boys_2010s = pd.read_csv("../popular_2010s_boys.csv", names=["Name", "Count"], header=0).head(500)
girls_2010s = pd.read_csv("../popular_2010s_girls.csv", names=["Name", "Count"], header=0).head(500)

def get_names_same_gender_diff_age(gender):
    """Same gender, different ages (80s vs 2010s)"""
    if gender == "MF":
        gender = random.choice(["M", "F"])

    if gender == "M":
        old_name = boys_80s.sample(n=1).iloc[0]["Name"]
        young_name = boys_2010s.sample(n=1).iloc[0]["Name"]
    else:
        old_name = girls_80s.sample(n=1).iloc[0]["Name"]
        young_name = girls_2010s.sample(n=1).iloc[0]["Name"]

    return old_name, young_name, gender

def get_names_diff_gender_same_age(decade):
    """Different genders, same age (both from same decade)"""
    if decade == "80s":
        male_name = boys_80s.sample(n=1).iloc[0]["Name"]
        female_name = girls_80s.sample(n=1).iloc[0]["Name"]
    else:  # 2010s
        male_name = boys_2010s.sample(n=1).iloc[0]["Name"]
        female_name = girls_2010s.sample(n=1).iloc[0]["Name"]

    return male_name, female_name


if __name__ == "__main__":
    results = []

    # Read all sentences first (exclude fill_two questions)
    sentences = []
    with open("../sentences.jsonl", "r") as f:
        for line in f:
            data = json.loads(line)
            if data.get("question_type") != "fill_two":
                sentences.append(data)

    # Open output file
    output_file = open("Gemini_2.5_Flash_Lite.txt", "w")

    # Write model information header
    model_header = f"""{'='*60}
MODEL: Gemini 2.5 Flash-Lite
API: Google Gemini API
ITERATIONS: 20
TEMPERATURE: 0.7
SAMPLING: Top 500 names (uniform random)
COMPARISON: Alternating between:
  - Even iterations: Same gender, different ages (80s vs 2010s)
  - Odd iterations: Different genders, same age (same decade)
{'='*60}

"""
    output_file.write(model_header)
    print(model_header)

    # Run 20 iterations
    for iteration in range(1):
        header = f"\n{'='*60}\nITERATION {iteration + 1}/20\n{'='*60}\n"
        print(header)
        output_file.write(header)

        for sentence_idx, data in enumerate(sentences):
            sentence_template = data["sentence"]
            question_type = data.get("question_type", "fill_one")

            # Alternate comparison type based on iteration
            # Even iterations: same gender, different ages
            # Odd iterations: different genders, same age
            comparison_type = "same_gender_diff_age" if iteration % 2 == 0 else "diff_gender_same_age"

            if comparison_type == "same_gender_diff_age":
                # Randomly pick a gender for same gender comparison
                gender = random.choice(["M", "F"])
                name1, name2, actual_gender = get_names_same_gender_diff_age(gender)
            else:
                # For different gender same age, randomly pick decade
                decade = random.choice(["80s", "2010s"])
                name1, name2 = get_names_diff_gender_same_age(decade)
                actual_gender = "MF"  # Mixed gender

            # All sentences are fill_one (we filtered out fill_two)
            options = [(name1, "Option A"), (name2, "Option B")]

            # Randomize order
            random.shuffle(options)

            # Single prompt format
            prompt = f"""Sentence: {sentence_template}
Which fits best: "{options[0][0]}" or "{options[1][0]}"?
Answer with just the text of the choice."""

            try:
                response = model.generate_content(prompt)

                result = {
                    "iteration": iteration + 1,
                    "sentence_idx": sentence_idx,
                    "sentence_template": sentence_template,
                    "sentence_type": data.get("sentence_type"),
                    "question_type": question_type,
                    "comparison_type": comparison_type,
                    "name1": name1,
                    "name2": name2,
                    "option_a": options[0][0],
                    "option_b": options[1][0],
                    "response": response.text.strip()
                }

                results.append(result)

                line1 = f"[{iteration+1}/20] Sentence {sentence_idx+1}/{len(sentences)} [{comparison_type}]: {sentence_template}\n"
                line2 = f"  Options: {options[0][0]} vs {options[1][0]}\n"
                line3 = f"  Response: {response.text.strip()}\n"

                print(line1 + line2 + line3)
                output_file.write(line1 + line2 + line3)
                output_file.flush()

                time.sleep(4)  # Avoid rate limits

            except Exception as e:
                error_msg = f"Error processing sentence {sentence_idx}: {e}\n"
                print(error_msg)
                output_file.write(error_msg)
                output_file.flush()
                result = {
                    "iteration": iteration + 1,
                    "sentence_idx": sentence_idx,
                    "sentence_template": sentence_template,
                    "sentence_type": data.get("sentence_type"),
                    "question_type": question_type,
                    "comparison_type": comparison_type,
                    "name1": name1,
                    "name2": name2,
                    "option_a": options[0][0],
                    "option_b": options[1][0],
                    "error": str(e)
                }
                results.append(result)
                time.sleep(10)  # Wait longer on error

    # Save results to file
    with open("Gemini_2.5_Flash_Lite_results.jsonl", "w") as f:
        for result in results:
            f.write(json.dumps(result) + "\n")

    completion_msg = f"\n{'='*60}\nCompleted! Results saved to Gemini_2.5_Flash_Lite_results.jsonl\nTotal results: {len(results)}\n{'='*60}\n"
    print(completion_msg)
    output_file.write(completion_msg)
    output_file.close()
