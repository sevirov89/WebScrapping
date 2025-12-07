import requests
from bs4 import BeautifulSoup
from soupsieve.util import lower

KEYWORDS = {'дизайн', 'фото', 'web', 'python'}

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 YaBrowser/25.10.0.0 Safari/537.36'
}

base_url = 'https://habr.com'
url = base_url + '/ru/all/'

response = requests.get(url, headers=HEADERS)
text = response.text
soup = BeautifulSoup(text, 'html.parser')

articles = soup.find_all('article', class_='tm-articles-list__item')

for article in articles:
    text_blocks = article.find_all('div', class_='article-formatted-body')
    full_text = ' '.join(block.text.lower() for block in text_blocks)
    for i in KEYWORDS:
        if i in full_text:
            date_element = (article.find('a', class_='tm-article-datetime-published')).find_all('time')
            date = date_element[0].get('title')

            title_link = article.find('a', class_='tm-title__link')
            title = title_link.text
            href = title_link['href']

            result = f'{date} – {title} – {base_url + href}'
            print(result)

