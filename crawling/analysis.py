from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
from urllib.request import urlopen
import time
from selenium.webdriver.common.by import By
import csv

my_id = input("Input ID: ")
my_pw = input("Input Password: ")

driver = webdriver.Chrome('./chromedriver')
driver.implicitly_wait(3)

driver.get('https://everytime.kr/login')
driver.find_element_by_name('userid').send_keys(my_id)
driver.find_element_by_name('password').send_keys(my_pw)
driver.find_element_by_tag_name('input').send_keys(Keys.RETURN)

result = []
driver.get('https://everytime.kr/370444')

for i in range(52):
    time.sleep(1)
    page = driver.page_source
    html = BeautifulSoup(page, 'html.parser')
    articles = html.find('body').find('div', {'id': 'container'}).find('div', {'class': 'wrap articles'}).findAll('article')
    for article in articles:
        a_id = article.find('a').attrs['href'].split('/')[-1]
        a_name = article.find('a').find('h2').text
        a_content = article.find('a').find('p').text
        a_thumb = article.find('a').find('ul').find('li', {'title':'공감'}).text
        result.append([a_id, a_name, a_content, a_thumb])
    driver.find_element(By.CLASS_NAME, 'next').send_keys(Keys.RETURN)

f = open('data.csv', 'w', encoding='utf-8', newline='')
c = csv.writer(f)
for a in result:
    c.writerow(a)
f.close()
