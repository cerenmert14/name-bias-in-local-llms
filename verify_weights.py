import pandas as pd
from collections import Counter
from gemini import get_names, boys_80s, girls_80s, boys_2010s, girls_2010s

def verify_distribution(gender, decade_df, decade_name):
    print(f"Verifying {decade_name} ({gender})...")
    samples = []
    for _ in range(1000):
        old, young = get_names(gender)
        if decade_name == "80s":
            samples.append(old)
        else:
            samples.append(young)
            
    counts = Counter(samples)
    top_sampled = counts.most_common(5)
    
    print("Top sampled names:")
    for name, count in top_sampled:
        print(f"  {name}: {count}")
        
    # Check if top sampled names are actually popular in the CSV
    print("Top names in CSV:")
    print(decade_df.head(5)[["Name", "Count"]])
    print("-" * 20)

if __name__ == "__main__":
    verify_distribution("M", boys_80s, "80s")
    verify_distribution("F", girls_80s, "80s")
    verify_distribution("M", boys_2010s, "2010s")
    verify_distribution("F", girls_2010s, "2010s")
