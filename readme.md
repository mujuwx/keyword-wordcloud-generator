# Keyword Word Cloud Generator

A simple Python script that generates word clouds from Helium 10 spreadsheets. Use it to visually represent themes in Amazon related keyword data (Magnet), or to quickly analyse how a particular title is ranking (Cerebro).

The script scans every Excel (`.xlsx`) file in a `source_data` folder, extracts the most common words from the **Keyword Phrase** column, removes common stop words, and creates a separate word cloud image for each spreadsheet.

## Features

- Batch processes all Excel files in a folder
- Automatically creates one PNG per spreadsheet
- Uses built-in English stop words
- Supports custom stop words
- Outputs high-resolution (1600 × 800) images

## Folder Structure

```
project/
│
├── keycloud.py
├── README.md
├── requirements.txt
│
├── source_data/
│   ├── games.xlsx
│   ├── stickers.xlsx
│   └── hobbies.xlsx
│
└── wordclouds/
```

The `wordclouds` folder will be created automatically if it doesn't already exist.

## Input Format

Each Excel file should contain the following columns:

| Column | Description |
|---------|-------------|
| Keyword Phrase | Search keyword or phrase |
| Search Volume | Monthly search volume (currently not used) |

Example:

| Keyword Phrase | Search Volume |
|----------------|--------------:|
| puzzle books | 12000 |
| sticker books | 8300 |
| colouring books | 6800 |

## Installation

Clone the repository:

```bash
git clone https://github.com/mujuwx/keyword-wordcloud-generator.git
cd keyword-wordcloud-generator
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Requirements

- Python 3.10+
- pandas
- matplotlib
- openpyxl
- wordcloud

## Usage

Place one or more Excel files into the `source_data` folder.

Run:

```bash
python keycloud.py
```

The script will process every `.xlsx` file and save the resulting images into the `wordclouds` folder.

Example output:

```
Processing: games.xlsx
Saved: wordclouds/games_wordcloud_freq.png

Processing: stickers.xlsx
Saved: wordclouds/stickers_wordcloud_freq.png

Done.
```

## Customising Stop Words

Edit the following section of the script:

```python
stopwords.update({
    "amazon",
    "uk"
})
```

This way, you can filter out any words that appear frequently but don't provide useful insight.

## Weighting

By default, each word is counted by frequency (once per keyword phrase).

To weight words by search volume instead, replace:

```python
word_frequencies[word] += 1
```

with:

```python
word_frequencies[word] += search_volume
```

The usefulness of either approach will depend on your source data and what you're trying to analyse.

## Output

Each spreadsheet generates a PNG similar to:

```
wordclouds/
├── games_wordcloud_freq.png
├── hobbies_wordcloud_freq.png
└── stickers_wordcloud_freq.png
```