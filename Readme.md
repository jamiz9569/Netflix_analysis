# Netflix Content Analysis Dashboard

## Problem Statement

Netflix offers thousands of movies and TV shows across different genres, countries, ratings, and release years. Analyzing such a large collection manually is difficult and time-consuming.

The goal of this project is to perform Exploratory Data Analysis (EDA) on Netflix content data and build an interactive Streamlit dashboard that helps users understand content distribution, identify trends, and gain insights into Netflix's catalog.

---

## Dataset Description

The dataset contains information about Netflix movies and TV shows.

### Features

| Column Name | Description |
|------------|-------------|
| show_id | Unique ID of the content |
| type | Movie or TV Show |
| title | Title of the content |
| director | Director name |
| cast | Cast members |
| country | Country of origin |
| date_added | Date when content was added to Netflix |
| release_year | Original release year |
| rating | Content rating |
| duration | Movie duration or number of seasons |
| listed_in | Genre/category |
| description | Brief summary of the content |

### Dataset Size
- 6,000+ Netflix titles
- Contains both Movies and TV Shows
- Includes categorical, temporal, and textual features

---

## Cleaning Steps

The following preprocessing steps were performed:

### 1. Data Loading
- Loaded the dataset using Pandas.
- Used tab-separated values format for reading the file.

### 2. Handling Missing Values
Missing values in important columns such as:
- Director
- Cast
- Country

were replaced with `"Unknown"`.

### 3. Removing Duplicates
- Checked for duplicate records.
- Removed duplicates if present.

### 4. Date Conversion
- Converted `date_added` into datetime format for time-based analysis.

### 5. Text Standardization
- Standardized text columns for consistency.
- Removed unnecessary spaces where required.

### 6. Feature Engineering
Created additional features such as:
- Duration in minutes for movies.
- Number of seasons for TV shows.
- Year added from the date column.

### 7. Data Validation
- Verified data types.
- Ensured cleaned data was ready for analysis and visualization.

---

## Key Insights

### 1. Movies Dominate the Platform
The Netflix catalog contains significantly more movies than TV shows.

### 2. Growth in Content Additions
Netflix experienced rapid growth in content additions, especially after 2015.

### 3. Diverse Audience Categories
Most content falls under ratings such as:
- TV-MA
- TV-14
- PG
- R

### 4. Global Content Distribution
Netflix hosts content from multiple countries, highlighting its international reach.

### 5. Recent Content Preference
A large portion of available content was released in the last decade.

### 6. Content Variety
Netflix offers content across numerous genres, ensuring a wide range of viewing options.

---

## Visualizations

### Dataset Overview
Displays a preview of the Netflix dataset, allowing users to understand the structure and available features.

### Movies vs TV Shows
Bar chart comparing the number of Movies and TV Shows available on Netflix.

**Insight:** Movies significantly outnumber TV Shows.

### Content Added Over Time
Line chart showing yearly additions to the Netflix platform.

**Insight:** Content additions increased sharply in recent years.

### Rating Distribution
Bar chart displaying the distribution of content ratings.

**Insight:** TV-MA and TV-14 are among the most common ratings.

### Top Countries
Visualization of countries contributing the highest number of titles.

**Insight:** A few countries contribute the majority of Netflix content.

### Release Year Analysis
Shows trends in content production by release year.

**Insight:** Most content originates from recent years.

---

## Conclusion

This project demonstrates the use of data cleaning, exploratory data analysis, and dashboard development to gain meaningful insights from Netflix content data.

The analysis reveals that:
- Movies dominate Netflix's catalog.
- Content additions have increased significantly over time.
- Netflix maintains a strong global presence.
- Modern content forms the majority of the platform's library.
- Content ratings indicate a broad target audience.

The Streamlit dashboard provides an intuitive way to explore these insights and serves as a foundation for more advanced analytics and recommendation systems.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Streamlit

---

## Dashboard Preview

The dashboard provides:
- Dataset overview
- Content distribution analysis
- Interactive visualizations
- Quick insights into Netflix content trends
