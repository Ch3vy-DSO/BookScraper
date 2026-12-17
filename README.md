
# BookScraper
![BookScraper — Ch3vy](<BookScraper_ киберпанк-парсер книг.png>)
### Ch3vy | Data Automation

Automated web scraping and data processing tool built with Python.

## Project overview

BookScraper automatically collects product information from the Books to Scrape demonstration website and exports structured data to Excel and CSV.

## Results

| Metric | Result |
|---|---:|
| Products collected | 1,000 |
| Catalog pages processed | 50 |
| Reported collection errors | 0 |
| Export formats | XLSX / CSV |

## Features

- Automated catalog pagination
- Product names, prices and categories
- Availability and ratings
- Product URLs
- Excel and CSV export
- Collection report
- Configurable collection limit

## Technology stack

- Python 3.12
- Requests
- BeautifulSoup
- Pandas
- OpenPyXL

## Installation

```bash
git clone https://github.com/Ch3vy-DSO/BookScraper.git
cd BookScraper
pip install -r requirements.txt
```

## Usage

Quick test:

```bash
python book_scraper.py --limit 20
```

Full catalog:

```bash
python book_scraper.py --limit 1000
```

## Sample dataset

- [Excel dataset](output/books.xlsx)
- [CSV dataset](output/books.csv)
- [Collection report](output/report.txt)

## Potential applications

- Product catalog collection
- Competitor price monitoring
- Market research
- Data processing automation

This is a demonstration project using a website designed for scraping practice. Other websites may require custom adaptations.

## Author

**[Ch3vy](https://github.com/Ch3vy-DSO)**

Python | Web Scraping | Data Automation | AI Solutions

---

**Automate the routine. Focus on the result.**
