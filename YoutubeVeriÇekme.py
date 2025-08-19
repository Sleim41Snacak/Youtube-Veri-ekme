#Youtube video içeriklerini çekip konsola yazdıran uygulama.
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import chromedriver_autoinstaller

chromedriver_autoinstaller.install()

print("Youtube Veri Çekme Uygulamasına Hoşgeldiniz!")
url = str(input("Lütfen videonun linkini giriniz:"))

options = Options()
options.add_argument("--headless")
driver = webdriver.Chrome(options=options)
driver.get(url)

WebDriverWait(driver,10).until(EC.presence_of_element_located((By.XPATH,'//*[@id="title"]/h1/yt-formatted-string')))

title = driver.find_element(By.XPATH,'//*[@id="title"]/h1/yt-formatted-string').text
likes = driver.find_element(By.XPATH,'//*[@id="top-level-buttons-computed"]/segmented-like-dislike-button-view-model/yt-smartimation/div/div/like-button-view-model/toggle-button-view-model/button-view-model/button/div[2]').text
views = driver.find_element(By.XPATH,'//*[@id="info"]/span[1]').text
channel = driver.find_element(By.XPATH, '//*[@id="channel-name"]/div/div/yt-formatted-string/a').text
date = driver.find_element(By.XPATH,'//*[@id="info"]/span[3]').text
subs = driver.find_element(By.XPATH,'//*[@id="owner-sub-count"]').text



print("Kanal:",channel)
print("Abone sayısı:",subs)
print("Video başlığı:",title)
print("Like sayısı:",likes)
print("Görüntülenme:",views)
print("Yayınlanma tarihi:",date)

driver.quit()