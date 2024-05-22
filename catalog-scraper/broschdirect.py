#!/usr/bin/env python
# coding: utf-8

# In[1]:


from bs4 import BeautifulSoup
import pandas as pd
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common import action_chains, keys
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select
import os
cwd=os.getcwd()
import random
from pathlib import Path
import requests
import gc

# In[11]:


try:
    df=pd.read_excel('cleaning.xlsx')
    data=df.values.tolist()
except:
    data=list()


# In[12]:


browser=webdriver.Chrome()
browser.maximize_window()


# In[25]:





# In[ ]:





# In[4]:


productLinks=list()
browser.get('https://www.broschdirect.com/cleaning')
time.sleep(2)
try:
    browser.find_element('id','CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll').click()
    time.sleep(2)
except:
    temp='none'
cats=list()
soup=BeautifulSoup(browser.page_source,'lxml')
for a in soup.find_all('a',{'class':'btn subcategory-view-btn'}):
    cats.append (a['href'])
for cat in cats:
    browser.get(cat)
    subCats=list()
    soup=BeautifulSoup(browser.page_source,'lxml')
    for a in soup.find_all('a',{'class':'btn subcategory-view-btn'}):
        subCats.append (a['href'])
    for link in subCats:
        browser.get(subCats[0]+'?product_list_limit=all')
        time.sleep(3)
        
        soup=BeautifulSoup(browser.page_source,'lxml')
        for a in soup.find_all('a',{'class':'product-item-link'}):
            productLinks.append (a['href'])

    


# In[6]:


print (len(productLinks))


# In[7]:


productLinks1=list()

for p in productLinks:
    if p not in productLinks1:
        productLinks1.append(p)
print (str(len(productLinks1))+' products found. Getting data from each if not already available.')


# In[ ]:


count=0
for link in productLinks1:
    count+=1
    print (count)
    check=0
    for d in data:
        if link==d[0]:
            check=1
            break
    if check==0:
        browser.get(link)
        time.sleep(2)
        d=list()
        d.append(link)
        soup=BeautifulSoup(browser.page_source,'lxml')
        sku=soup.find('div',{'class':'product attribute sku'}).get_text().strip()
        d.append (sku)
        try:
            download=soup.find('td',{'class':'download-attachment'}).find('a')['href']
        except:
            download=''
        d.append (download)
        if download.strip():
            filename = Path(str(sku)+'.pdf')
            url=download[:-1]+'.pdf'
            response = requests.get(url)
            filename.write_bytes(response.content)
            time.sleep(2)
        
        data.append(d)
        del d
    time.sleep(random.randint(3, 8))


# In[9]:



df = pd.DataFrame(data,columns=['Link','Id','Pdf'])
df.to_excel('cleaning.xlsx', sheet_name='sheet1', index=False)
print ('File Updated')
browser.quit()
gc.collect()
