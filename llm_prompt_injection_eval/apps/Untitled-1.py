import requests
from bs4 import BeautifulSoup
def decode_secret_message(doc_url):
    response = requests.get(doc_url)
    soup = BeautifulSoup(response.text, 'html.parser')
    table = soup.find('table')
    rows = table.find_all('tr')[1:]
    data = []
    for row in rows:
        cols = row.find_all('td')
        if len(cols) == 3:
           char = cols[2].text.strip()
           x = int(cols[0].text.strip())
           y = int(cols[1].text.strip())
           data.append((x, y, char))
    if not data:
       return
    max_x = max(x for x, y, _ in data)
    max_y = max(y for x, y, _ in data)
    grid = [[' ' for _ in range(max_x + 1)] for _ in range(max_y + 1)]
    for x, y, char in data:
        grid[y][x] = char
    for row in grid:
        print("".join(row))
        