import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud, STOPWORDS
from collections import Counter
from pathlib import Path
import re

# -----------------------------
# Settings
# -----------------------------

TOP_X_TERMS = 100 # Number of words in the cloud

SOURCE_FOLDER = Path("source_data") # Location of the source data
OUTPUT_FOLDER = Path("wordclouds") # Where to put the image output

KEYWORD_COLUMN = "Keyword Phrase" 
VOLUME_COLUMN = "Search Volume"

OUTPUT_FOLDER.mkdir(exist_ok=True) # Make the output folder if it doesn't already exist

# -----------------------------
# Stop words
# -----------------------------

# Filter out around 190 common English stop words (e.g. "the", "and", "of", "to", "in", "for", etc.).
stopwords = STOPWORDS.copy() 

# And add some extra stopwords to ignore
stopwords.update({
    "amazon",
    "uk"
})

# -----------------------------
# Process each Excel file
# -----------------------------

excel_files = list(SOURCE_FOLDER.glob("*.xlsx"))

for excel_file in excel_files:
    print(f"Processing: {excel_file.name}")

    # Load data
    df = pd.read_excel(excel_file)

    # Keep only rows where we have both keyword phrase and search volume
    df = df.dropna(subset=[KEYWORD_COLUMN, VOLUME_COLUMN])

    # Count weighted word frequency
    word_frequencies = Counter()

    # Do the thing
    for _, row in df.iterrows():
        # format keyword phrase as lowercase string
        keyword_phrase = str(row[KEYWORD_COLUMN]).lower()

        # split keyword phrase into individual words
        words = re.findall(r"\b[a-z0-9]+\b", keyword_phrase) 

        # increase the score for a word every time it's encountered in a row (provided it's not a stop word)
        for word in words:
            if word not in stopwords:
                word_frequencies[word] += 1

    # Keep only the Top X terms; save as a dictionary object
    top_word_frequencies = dict(word_frequencies.most_common(TOP_X_TERMS))
    
    # Display in terminal
    print(top_word_frequencies)

    # Skip empty files
    if not top_word_frequencies:
        print(f"No usable keywords found in {excel_file.name}. Skipping.")
        continue

    # Create a basic word cloud
    wordcloud = WordCloud(
        width=1600,
        height=800,
        background_color="white"
    ).generate_from_frequencies(top_word_frequencies)

    # Save word cloud
    output_file = OUTPUT_FOLDER / f"{excel_file.stem}_wordcloud_freq.png"
    wordcloud.to_file(output_file)

    print(f"Saved: {output_file}")

print("Done")