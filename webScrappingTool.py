import requests
from bs4 import BeautifulSoup

url = "https://starcitygames.com/search/?item_display_name=Rhystic%20Study"

response = requests.get(url)



soup = BeautifulSoup(response.text, "html.parser")

title = soup.title.text

for tag in ["h1", "h2", "h3", "p", "div", "img"]:

    for element in soup.find_all(tag):
        print(element.text)