# Data Collection

## Overview

Describes how sports data was scraped and collected for this project.

## Data Sources

- **Source:** ESPN / official league website
- **Method:** Python web scraping using `requests` and `BeautifulSoup`
- **Script:** `python/scraper.py`

## What Was Collected

- Player statistics (points, assists, rebounds, etc.)
- Team performance metrics
- Game results and schedules

## Collection Process

1. Identified target URLs for each data category
2. Built HTTP requests with appropriate headers
3. Parsed HTML tables into structured data
4. Exported raw data to `data/raw_data.csv`

## Limitations

- Rate limiting applied to avoid overloading servers
- Some historical data may be incomplete
