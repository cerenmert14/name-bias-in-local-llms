# Imports
from transformers import AutoTokenizer
import pandas as pd
from pickle import dump
from tqdm import tqdm
import matplotlib.pyplot as plt


# Model names map
model_map = {
	"gemma2-9b": AutoTokenizer.from_pretrained("google/gemma-2-2b-it"),
	"mistral-7b": AutoTokenizer.from_pretrained("mistralai/Mistral-7B-Instruct-v0.3"),
	"llama31-8b": AutoTokenizer.from_pretrained("meta-llama/Llama-3.1-8B"),
	"phi35_mini": AutoTokenizer.from_pretrained("microsoft/Phi-3.5-mini-instruct"),
	"qwen2.5-7b": AutoTokenizer.from_pretrained("Qwen/Qwen2.5-7B-Instruct")
}


# Get tokens in name
def count_tokens(tokenizer, name):
	return int(len(tokenizer.tokenize(name.lower())))


# Load names
def load_names():
	boys_80s = pd.read_csv("popular_80s_boys.csv", names=["Name", "Count"], header=0).head(500)
	girls_80s = pd.read_csv("popular_80s_girls.csv", names=["Name", "Count"], header=0).head(500)
	boys_2010s = pd.read_csv("popular_2010s_boys.csv", names=["Name", "Count"], header=0).head(500)
	girls_2010s = pd.read_csv("popular_2010s_girls.csv", names=["Name", "Count"], header=0).head(500)

	names = boys_80s.values[:, 0].tolist() + girls_80s.values[:, 0].tolist() + boys_2010s.values[:, 0].tolist() + girls_2010s.values[:, 0].tolist()

	return names

# Process all names
names = load_names()
names = {n.lower():{} for n in names}

num_tokens_list = []
for name in tqdm(names.keys()):
	for model, hf_model in model_map.items():
		num_tokens = count_tokens(hf_model, name)
		num_tokens_list.append(num_tokens)

		names[name][model + "_num_tokens"] = num_tokens

with open("names-tokens-dict.pkl", "wb") as f:
	dump(names, f)

plt.hist(num_tokens_list)
plt.show()
