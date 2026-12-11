import requests
import re # to allow python to find values inside date_display

headers = {
    "AIC-User-Agent": "museum-denier (glisengaard@berklee.edu)",
    "User-Agent": "museum-denier (glisengaard@berklee.edu)",
}

search = input("What would you like to look for? ")
min_year = int(input("What would you like the starting year for your search to be? "))
max_year = int(input("What would you like the ending year for your search to be? "))

params = { 
	'q' : search,
	'fields' : "title,artist_display,date_display"
}

response = requests.get("https://api.artic.edu/api/v1/artworks/search", params=params, headers=headers)

def format_and_print(data, min, max):
    art_data = data['data']

    for d in art_data: # I hate the way this looks but I couldn't figure anything else to format it as requested on canvas
        if d['date_display'].isdigit() and min <= int(d['date_display']) <= max:
            print(f"{d['title']} is by {d['artist_display']} which was displayed on {d['date_display']}")

format_and_print(response.json(), min_year, max_year)