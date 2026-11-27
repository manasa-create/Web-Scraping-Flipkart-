import pandas as pd
import requests
from bs4 import BeautifulSoup

product_name=[]
prices=[]
descriptions=[]
reviews=[]

for i in range(2,12):
    url="https://www.flipkart.com/search?q=mobiles+under+50%2C000&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page="+str(i)
    r=requests.get(url)
  
    soup=BeautifulSoup(r.text,"lxml")
    box=soup.find("div",class_="QSCKDh dLgFEE")
    names=box.find_all("div",class_="RG5Slk")
    
    print(names)
    for item in names:
        product_name.append(item.get_text(strip=True))
   
    price=box.find_all("div",class_="hZ3P6w DeU9vF")
    for item in price:
        prices.append(item.get_text(strip=True))
   
    description=box.find_all("ul",class_="HwRTzP")
    for item in description:
        descriptions.append(item.get_text(strip=True))
   
print(len(product_name),len(prices),len(descriptions))
df=pd.DataFrame({"Producr Name": product_name,
                 "Prices":prices,
                 "Description":descriptions
                 })

df.to_csv(
    r"C:\Users\MANASA.CH\OneDrive\Documents\Webnscraping_flipkart.csv",
    index=False
)