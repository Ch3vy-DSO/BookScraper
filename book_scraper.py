"""Educational catalog scraper for books.toscrape.com."""
import argparse
import time
from pathlib import Path
from urllib.parse import urljoin, urlparse
import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE = 'https://books.toscrape.com/'

def fetch(session, url):
    if urlparse(url).netloc != urlparse(BASE).netloc:
        raise ValueError('Unexpected domain')
    time.sleep(0.3)
    response = session.get(url, timeout=20)
    response.raise_for_status()
    return BeautifulSoup(response.content, 'html.parser')

def parse_book(soup, url):
    main = soup.select_one('.product_main')
    return {'Title': main.select_one('h1').get_text(strip=True),
            'Price (GBP)': float(main.select_one('.price_color').get_text(strip=True).replace('£','')),
            'Category': soup.select('.breadcrumb li a')[-1].get_text(strip=True),
            'Rating': next((i for i in main.select_one('.star-rating')['class'] if i != 'star-rating'), ''),
            'Availability': ' '.join(main.select_one('.availability').stripped_strings), 'URL': url}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=1000)
    args = parser.parse_args()
    if not 1 <= args.limit <= 1000: parser.error('limit must be 1–1000')
    rows, seen, pages = [], set(), set()
    errors = []
    url = BASE
    with requests.Session() as session:
        session.headers['User-Agent'] = 'EducationalBookScraper/1.0'
        while url and url not in pages and len(rows) < args.limit:
            pages.add(url)
            try: soup = fetch(session, url)
            except requests.RequestException as e:
                errors.append(f'{url}: {e}'); break
            for a in soup.select('article.product_pod h3 a'):
                book = urljoin(url, a['href'])
                if book in seen: continue
                seen.add(book)
                try: rows.append(parse_book(fetch(session, book), book))
                except (requests.RequestException, AttributeError, ValueError, KeyError, IndexError) as e:
                    errors.append(f'{book}: {e}'); continue
                print(f'{len(rows)}/{args.limit}: {rows[-1]["Title"]}', flush=True)
                if len(rows) >= args.limit: break
            nxt = soup.select_one('li.next a')
            url = urljoin(url, nxt['href']) if nxt else None
    out = Path('output'); out.mkdir(exist_ok=True)
    df = pd.DataFrame(rows, columns=['Title','Price (GBP)','Category','Rating','Availability','URL']).drop_duplicates('URL')
    df.to_csv(out/'books.csv', index=False, encoding='utf-8-sig')
    with pd.ExcelWriter(out/'books.xlsx', engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Books')
        ws = writer.sheets['Books']; ws.freeze_panes = 'A2'; ws.auto_filter.ref = ws.dimensions
        for col, width in zip('ABCDEF', [65,16,25,15,30,85]): ws.column_dimensions[col].width = width
        for cell in ws[1]:
            from openpyxl.styles import Font, PatternFill
            cell.font = Font(bold=True, color='FFFFFF'); cell.fill = PatternFill('solid', fgColor='17365D')
    report = f'Requested: {args.limit}\nCollected: {len(df)}\nPages visited: {len(pages)}\nErrors: {len(errors)}\n' + '\n'.join(errors)
    (out/'report.txt').write_text(report, encoding='utf-8'); print(report)
    return 0 if len(df) == args.limit and not errors else 1

if __name__ == '__main__':
    raise SystemExit(main())
