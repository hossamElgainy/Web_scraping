import requests
from bs4 import BeautifulSoup
import csv
from itertools import zip_longest

job_name= []
company_name=[]
location_name =[]
skills=[]

result = requests.get("https://wuzzuf.net/search/jobs/?a=hpb&q=.net")
src =result.content
soap = BeautifulSoup(src,"lxml")
job_titles = soap.find_all("h2", {"class":"css-193uk2c"})
companies = soap.find_all("a", {"class":"css-ipsyv7"})
location_names =soap.find_all("span", {"class":"css-16x61xq"})
job_skills =soap.find_all("div", {"class":"css-1rhj4yg"})
for i in range(len(job_titles)):    
    job_name.append(job_titles[i].text)
    company_name.append(companies[i].text)
    location_name.append(location_names[i].text)
    skills.append(job_skills[i].text)

fileList = [job_name,company_name,location_name,skills]
exported = zip_longest(*fileList)
with open("/Users/DELL/joptest.csv","w") as myFile:
    wr=csv.writer(myFile)
    wr.writerow(["Jop Title","Company Name","Location","skills"])
    wr.writerows(exported)
