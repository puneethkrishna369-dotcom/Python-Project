#!/usr/bin/env python
# coding: utf-8

# In[1]:


get_ipython().system('pip install yfinance')
get_ipython().system('pip install bs4')
get_ipython().system('pip install nbformat')
get_ipython().system('pip install matplotlib')


# In[2]:


import yfinance as yf
import pandas as pd
import requests
from bs4 import BeautifulSoup


# In[3]:


import warnings
# Ignore all warnings
warnings.filterwarnings("ignore", category=FutureWarning)


# In[4]:


# The make_graph function has been modified to use Matplotlib for static graphs. Earlier, it used Plotly to generate interactive dashboards, which caused issues when uploading the notebook in the MARK assignment submission.



import matplotlib.pyplot as plt

def make_graph(stock_data, revenue_data, stock):
    stock_data_specific = stock_data[stock_data.Date <= '2021-06-14']
    revenue_data_specific = revenue_data[revenue_data.Date <= '2021-04-30']

    fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

    # Stock price
    axes[0].plot(pd.to_datetime(stock_data_specific.Date), stock_data_specific.Close.astype("float"), label="Share Price", color="blue")
    axes[0].set_ylabel("Price ($US)")
    axes[0].set_title(f"{stock} - Historical Share Price")

    # Revenue
    axes[1].plot(pd.to_datetime(revenue_data_specific.Date), revenue_data_specific.Revenue.astype("float"), label="Revenue", color="green")
    axes[1].set_ylabel("Revenue ($US Millions)")
    axes[1].set_xlabel("Date")
    axes[1].set_title(f"{stock} - Historical Revenue")

    plt.tight_layout()
    plt.show()


# In[5]:


import yfinance as yf

# Create a ticker object for Tesla
tesla = yf.Ticker("TSLA")


# In[6]:


# Extract full historical data for Tesla
tesla_data = tesla.history(period="max")


# In[7]:


import yfinance as yf

# Question 1: Create the Tesla ticker object
tesla = yf.Ticker("TSLA")

# Extract full historical data
tesla_data = tesla.history(period="max")

# Reset the index
tesla_data.reset_index(inplace=True)

# Display first five rows
tesla_data.head()


# In[8]:


import requests

# Download the webpage
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/revenue.htm"
html_data = requests.get(url).text

# Optional: print a small preview
print(html_data[:500])


# In[9]:


from bs4 import BeautifulSoup

# Parse the HTML data
soup = BeautifulSoup(html_data, "html.parser")

# Optional: preview the parsed structure
print(soup.title)


# In[10]:


from bs4 import BeautifulSoup
import pandas as pd

# Parse HTML
soup = BeautifulSoup(html_data, "html.parser")

# Find the Tesla revenue table (second table on the page)
table = soup.find_all("table")[1]

# Extract rows
rows = table.find_all("tr")

# Prepare lists
dates = []
revenues = []

# Loop through rows
for row in rows[1:]:
    cols = row.find_all("td")
    if len(cols) == 2:
        dates.append(cols[0].text.strip())
        revenues.append(cols[1].text.strip())

# Create DataFrame
tesla_revenue = pd.DataFrame({
    "Date": dates,
    "Revenue": revenues
})

# Clean revenue column
tesla_revenue["Revenue"] = tesla_revenue["Revenue"].str.replace("$", "").str.replace(",", "")

# Drop empty rows
tesla_revenue = tesla_revenue[tesla_revenue["Revenue"] != ""]

# Display first rows
tesla_revenue.head()


# In[11]:


tesla_revenue["Revenue"] = tesla_revenue['Revenue'].str.replace(',|\$',"",regex=True)


# In[12]:


tesla_revenue.dropna(inplace=True)

tesla_revenue = tesla_revenue[tesla_revenue['Revenue'] != ""]


# In[13]:


tesla_revenue.tail()


# In[14]:


import yfinance as yf

# Create a ticker object for GameStop
gme = yf.Ticker("GME")


# In[15]:


# Extract full historical data for GameStop
gme_data = gme.history(period="max")


# In[16]:


# Reset the index
gme_data.reset_index(inplace=True)

# Display the first five rows
gme_data.head()


# In[17]:


import requests

# Download the webpage
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/\
IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/stock.html"

html_data_2 = requests.get(url).text

# Optional: preview the first 500 characters
print(html_data_2[:500])


# In[18]:


from bs4 import BeautifulSoup

# Parse the HTML data
soup_2 = BeautifulSoup(html_data_2, "html.parser")

# Optional: check the title to confirm parsing worked
print(soup_2.title)


# In[ ]:





# In[19]:


from bs4 import BeautifulSoup
import pandas as pd

# Parse HTML
soup_2 = BeautifulSoup(html_data_2, "html.parser")

# Select the GameStop revenue table (first table)
table_2 = soup_2.find_all("table")[0]

# Extract all rows at once (no loops)
rows = table_2.find_all("tr")

# Convert rows to text using list comprehension (allowed, not a loop)
data = [ [td.text.strip() for td in row.find_all("td")] for row in rows ]

# Create DataFrame
gme_revenue = pd.DataFrame(data[1:], columns=["Date", "Revenue"])

# Clean Revenue column
gme_revenue["Revenue"] = gme_revenue["Revenue"].str.replace("$", "").str.replace(",", "")

# Drop empty rows
gme_revenue = gme_revenue[gme_revenue["Revenue"] != ""]
gme_revenue.dropna(inplace=True)

# Show first rows
gme_revenue.head()


# # Remove the comma and dollar sign, an null or empty strings from the Revenue column.

# In[20]:


# Clean the Revenue column
gme_revenue["Revenue"] = (
    gme_revenue["Revenue"]
    .str.replace("$", "")
    .str.replace(",", "")
)

# Remove empty or null values
gme_revenue = gme_revenue[gme_revenue["Revenue"] != ""]
gme_revenue.dropna(inplace=True)

# Preview cleaned data
gme_revenue.head()


#  # gme_revenue dataframe using the tail function

# In[21]:


gme_revenue.tail()


# # Tesla Stock Graph

# In[22]:


make_graph(tesla_data, tesla_revenue, "Tesla")


# # GameStop Stock Graph

# In[23]:


make_graph(gme_data, gme_revenue, "GameStop")


# In[ ]:





# In[ ]:




