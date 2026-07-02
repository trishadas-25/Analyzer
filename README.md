# Product Feedback Analyzer

## Overview

Product Feedback Analyzer is a Python-based application that analyzes customer reviews from a CSV file. It automatically categorizes reviews into themes, performs basic sentiment analysis, identifies the top pain points, suggests product improvements, and generates charts and a report.

---

## Features

- Analyze reviews from any CSV file
- Categorize reviews into themes
- Perform sentiment analysis (Positive, Negative, Neutral)
- Identify the top 3 customer pain points
- Suggest product improvements
- Generate a text report
- Create bar and pie charts automatically
- Handle invalid file names gracefully

---

## Technologies Used

- Python
- Pandas
- Matplotlib

---

## Project Structure

```
Product-Feedback-Analyzer/
│
├── analyzer.py
├── reviews.csv
├── report.txt
├── requirements.txt
├── README.md
├── .gitignore
│
├── charts/
│   ├── theme_count.png
│   └── theme_distribution.png
│
└── screenshots/
```

---

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

## Run the Project

```bash
python analyzer.py
```

When prompted, enter the CSV filename:

```
reviews.csv
```

---

## Sample Output

The program generates:

- Theme analysis
- Sentiment analysis
- Top 3 pain points
- Feature suggestions
- report.txt
- theme_count.png
- theme_distribution.png

---

## Future Improvements

- AI-powered sentiment analysis
- Interactive dashboard
- Support for Excel files
- Automatic review scraping
- Export results as PDF

---

## Author

Trisha Das