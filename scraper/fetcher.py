import requests 
#This file takes the url and returns the HTML
HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:126.0) Gecko/20100101 Firefox/126.0"
}

def get_html(url):
    try:
        response = requests.get(url, headers =HEADERS) #Tries to get an html
        response.raise_for_status() # Raises an exception instead of returning garbage html.
        return response.text #Raw html as a string. Needs to be passed to the parser.
    except requests.RequestException as e:
        print(f"Error fetching {url}, {e}")
        return None