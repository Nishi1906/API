import requests
url = "https://catfact.ninja/fact"
response = requests.get(url)
if response.status_code == 200:
    data = response.json()
    cat_fact = data['fact']
    print("Ready for a Random Cat Fact: \n Here You Go")
    print(cat_fact)
else:
    print("Couldn't fetch a cat fact right now. Try again later!")
