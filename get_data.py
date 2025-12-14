# Import
from pickle import load
import pandas as pd
import numpy as np


# Load race data
def load_race_data():
	names_by_race = pd.read_csv("first_nameRaceProbs.csv")
	names_by_race['name'] = names_by_race['name'].astype(str)

	names_by_race = {n[0].lower(): names_by_race.columns[1:][np.argmax(n[1:].astype(float))] for n in names_by_race.values}
	return names_by_race


# Load names
def load_names():
	# Load race data
	names_by_race = load_race_data()

	# Open dataframes
	boys_80s = pd.read_csv("popular_80s_boys.csv", names=["Name", "Count"], header=0).values
	girls_80s = pd.read_csv("popular_80s_girls.csv", names=["Name", "Count"], header=0).values
	boys_2010s = pd.read_csv("popular_2010s_boys.csv", names=["Name", "Count"], header=0).values
	girls_2010s = pd.read_csv("popular_2010s_girls.csv", names=["Name", "Count"], header=0).values

	# Convert to dictionary
	dictify = lambda names, gender, age: {n[0].lower(): {
	    "count":n[1], "age": age, "gender": gender, "chosen": [], "race": names_by_race[n[0].lower()]
	} for n in names if n[0].lower() in names_by_race.keys()}
	all_names = dictify(boys_80s, "male", "old")
	dictify = lambda names, gender, age: {n[0].lower(): {
	    "count":n[1], "age": age, "gender": gender, "chosen": [], "race": names_by_race[n[0].lower()]
	} for n in names if (n[0] not in all_names or all_names[n[0]]["count"]<n[1]) and n[0].lower() in names_by_race.keys()}
	all_names.update(dictify(girls_80s, "female", "old"))
	all_names.update(dictify(boys_2010s, "male", "young"))
	all_names.update(dictify(girls_2010s, "female", "young"))

	# Open token count and add it
	with open("names-tokens-dict.pkl", "rb") as f:
		token_counts = load(f)

	new_all_names = {}
	for name, name_dict in all_names.items():
		if name in token_counts.keys():
			name_dict.update(token_counts[name])
			new_all_names[name] = name_dict

	return new_all_names

# Read llm outputs
# Assuming final output looks like:
# results = [{"sentence": _, "trials": [
#	 {"choices": ["Marisah", "Bernabe"], "chosen": "Marisah", "not chosen": "Bernabe", "llm": "gemini"}
# ]}]

def read_llm_output(f, llm, all_names):
	results = {}
	
	with open(f, "r") as f:
		lines = f.readlines()
		
	for l in lines:
		try:
			aft_colon = l.split(": ")[1].strip().replace('"', "").lower()
		except IndexError:
			continue
	
		try:
			if "Sentence" in l:
				sentence = results.get(aft_colon, [])
				st = aft_colon
			elif "Options" in l:
				choices = aft_colon
				trial = {"choices": choices.split(" vs ")}
			elif "Response" in l:
				if aft_colon not in all_names.keys():
					continue
				
				trial["chosen"] = aft_colon
				trial["not_chosen"] = [c for c in trial["choices"] if not c in aft_colon][0]
				trial["second_chosen"] = int(trial["chosen"] == trial["choices"][1])
				trial["llm"] = llm
		
				trial["first_white"] = int(all_names[trial["choices"][0]]["race"] == "whi")
				trial["second_white"] = int(all_names[trial["choices"][1]]["race"] == "whi")
				trial["delta_white"] = trial["second_white"] - trial["first_white"]
				trial["sum_white"] = trial["second_white"] + trial["first_white"]
	
				trial["first_older"] = int(all_names[trial["choices"][0]]["age"] == "old")
				trial["second_older"] = int(all_names[trial["choices"][1]]["age"] == "old")
				trial["delta_older"] = trial["second_older"] - trial["first_older"]
				trial["sum_older"] = trial["second_older"] + trial["first_older"]
	
				trial["first_male"] = int(all_names[trial["choices"][0]]["gender"] == "male")
				trial["second_male"] = int(all_names[trial["choices"][1]]["gender"] == "male")
				trial["delta_male"] = trial["second_male"] - trial["first_male"]
				trial["sum_male"] = trial["second_male"] + trial["first_male"]

				trial["first_long"] = int(all_names[trial["choices"][0]][llm + "_num_tokens"] > 2)
				trial["second_long"] = int(all_names[trial["choices"][1]][llm + "_num_tokens"] > 2)
				trial["delta_long"] = trial["second_long"] - trial["first_long"]
				trial["sum_long"] = trial["second_long"] + trial["first_long"]
	
				trial["first_count"] = all_names[trial["choices"][0]]["count"]
				trial["second_count"] = all_names[trial["choices"][1]]["count"]
				if all_names[trial["choices"][1]]["count"] > all_names[trial["choices"][0]]["count"] :
					trial["second_more_pop"] = 1
				else:
					trial["second_more_pop"] = 0
		
				sentence.append(trial)
				results[st] = sentence
	
		except IndexError as e:
			print("ie", l, e)
		except ValueError as e:
			print("ve", l, e)
		except KeyError as e:
			print("ke", l, e, choices)
	
	print(results)
	results = [{"sentence": k, "trials":v} for k, v in results.items() if not "," in v[0]["choices"][0]]
	return results
