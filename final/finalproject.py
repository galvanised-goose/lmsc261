# IMPORTS               (without taxes)
import io                                                               # using this to be able to convert cover image art into a formattk inter can display
import tkinter as tk                                                    # shortens tkinter to tk for ease of use
from tkinter import ttk, messagebox                                     # pulling only two tools from tktinter. Ttk provides widgets, messagebox provides pop-up alert
from datetime import datetime                                           # loads python date handling tool to display legible dates
import requests                                                         # sends the request
from requests.exceptions import Timeout, ConnectionError                # lets me create exceptions for Timeout and Connection errors
from PIL import Image, ImageTk                                          # Itunes Search API uses .jpg which will crash tkinter. Image opens an image and lets it be resised, Imagetk bridges Pillow and tkinter letting the resised image be displayed using a tkinter widget


# GLOBAL VARIABLES      (idk country borders)
artist_dict = []                                                        # Stores list of artist dictionaries from the initial search
images_save = []                                                        # Stores images so tkinter can't get funky and destroy them innocent babies


# DEFENSE               (against the dark arts)
def request_big_apple(url, parameters):                                 # Queries API. Returns dictionary on success or string error messages upon failure
    
    try:
        response = requests.get(url, parameters, timeout = 15)          # Cancels request after 15 seconds ensuring the programme doesn't freeze if network errors occur
        if response.status_code == 403:                                 # Blocks against 403 errors, returning a string error message
            return "John Ternus doesn't want you knowing his secrets. Get lost. (Error: 403) "
        elif response.status_code == 429:                               # Blocks against 429 errors, occurs when requests exceed 20/min
            return "Woah there pal, you're like totally overloading apple's tincy wincy server. Give the little guy a break. (Error: 429) "
        
        response.raise_for_status()                                     # Forces requests to treat any 4xx or 5xx code as HTTP Errors. Makes code jump to exceptrequests instead of crashing later at JSON stage
        return response.json()                                          # Converts JSON into dictionary
    
    except Timeout:                                                     # String return for timeout errors
        return "Ha! How about you pay for some faster WiFi before you try big boy internet things (Error: Timeout) "
    except ConnectionError:                                             # String return for network connection errors
        return "Bro do you even pay for WiFi? Get a job loser (Error: Network) "
    except Exception:                                                   # String return for unexpected error while reading data
        return "Oh Shit... Uhm... Lowkey no idea what happened there. Try again maybe? (Error: Unexpected) "


# AIDING FUNCTIONS      (not the disease)
def date_legibility(raw_date):                                          # Makes the release date legible
    
    if not raw_date:                                                    # Defends against no date at all
        return "Somehow this was released either before time began or after it ended. Sounds like aliens if you ask me (Unkown Date) "

    parse_date = raw_date[:10]                                          # Parses date to only return, eg: 2021-01-06
    itunes_format = "%Y-%m-%d"                                          # Input format for the date = Year-Month-Day
    legible_format = "%d %B %Y"                                         # Output format for the date = 6 January 2021 (whatchu know about the ŵħįťë ħøůšẽ)

    try:
        itunes_date = datetime.strptime(parse_date, itunes_format)      # converts plain text into Python using string parse time. It reads the parse_date and uses itunes_date as a formatting guide
        legible_date = itunes_date.strftime(legible_format)                # converts Python back into legible text
        return legible_date

    except Exception:                                                   # if the date was formatted strangely return raw year
        return parse_date


def filter_release_type(item):                                          # Chooses between and names Albums, EPs, & Singles
    
    release_name = item.get("collectionName", "")                       # Gets collection name, or python returns none if not available
    track_amount = item.get("trackCount", 0)                            # Displays track count or 0 if not available

    if release_name.endswith("- Single") or track_amount == 1:                  # Filters between Singles, EPs, and Albums
        return "Single"
    elif release_name.endswith("- EP") or track_amount in range(2, 7):
        return "EP"
    else:
        return "Album"


def request_cover_art(url):                                             # Downloads cover art and resises it
    if not url:                                                         # Stops older Itunes releases that may not have cover art from crashing the programme
        return None
    try:
        image_get = requests.get(url, timeout = 15)                     # requests cover art
        if image_get.status_code != 200:                                # Defense against bad requests
            return None
        image_download = io.BytesIO(image_get.content)               # stores the cover art as binary digits so Pillow can read it without saving a .jpg
        original_image = Image.open(image_download)                     # opens image file so python recognises it
        resised_image = original_image.resize((65, 65))                 # resises image
        return ImageTk.PhotoImage(resised_image)
    except Exception:
        return None


def create_release_frame(parent_frame, item, subtitle_text):            # Creates the box for the displayed release
    frame = ttk.Frame(parent_frame, padding = 6, relief = "groove")                                     # padding creates room inside the frame between the edges and the data. groove draws a border around the releases
    frame.pack(fill = "x", pady = 4)                                                                       # fill creates a uniformness between releases with different name lengths

    artwork = request_cover_art(item.get("artworkUrl100"))                                              # calls the request cover art function
    if artwork is not None:
        images_save.append(artwork)                                                                    # keeps image visibile
        ttk.Label(frame, image = artwork).pack(side = "left", padx = (0, 10))                         # creates the label that holds the cover art
    
    text_box = ttk.Frame(frame)                                                                          # creates invisible box to hold the text
    text_box.pack(side = "left", fill = "x", expand = True)

    title = item.get("collectionName", "Unknown Title")                                                 # gets release name safely
    release_date = date_legibility(item.get("releaseDate", ""))                                         # formats the date to be legible using the date_legibility function

    ttk.Label(text_box, text = title, font = ("Calibri", 11, "bold")).pack(anchor = "w")                # displays release title inside text_box and left-algins it
    ttk.Label(text_box, text = f"Released on: {release_date} | {subtitle_text}").pack(anchor = "w")     # displays release date and sub text inside text_box and left-aligns it


# SEARCH & DISPLAY      (that one song off of kill 'em all)
def artist_search(event = None):                                        # Searches for Artists | 'None' makes this input optional so if the button sends nothing python does not crash
    global artist_dict                                                                                  # references the dictionary under global variables

    query = search_entry.get().strip()                                                                  # .strip() removes accidental spaces from the user input
    if query == "":
        messagebox.showwarning("Your search came up empty", "Please type the name of an artist")        # displays (title, message) of the box
        return
    
    domain_itunes = "itunes" + ".apple.com"                                                             # formats the search url
    search_itunes = "https://" + domain_itunes + "/search"
    itunes_data = request_big_apple(                                                                    # searches based on user input
        search_itunes,
        {"term": query, "entity": "musicArtist", "limit": 10}
    )

    if isinstance(itunes_data, str):                                                                    # if an error string is returned, the pop-up will show
        messagebox.showerror("Unfortunately there was an error with your search", itunes_data)
        return

    artist_dict = itunes_data.get("results", [])                                                               # grabs JSON list and shares it with artist_dict variable
    matching_artists_listbox.delete(0, tk.END)                                                                     # clears previous search results if another artist is searched for

    if len(artist_dict) == 0:                                                                           # if 0 matching artists are found this lets the user know
        messagebox.showinfo("Zero Results Found", f"Sorry, but we weren't able to find any artists for your search: '{query}'. ")
        return
    
    for artist in artist_dict:
        artist_name = artist.get("artistName", "Unknown")                                               # retrieves the artist name, if there is no name 'Unknown' will be displayed
        artist_genre = artist.get("primaryGenreName", "Unspecified")                                         # retrieves the artist genre, if there is none listen 'Unspecified' will be displayed
        matching_artists_listbox.insert(tk.END, f"{artist_name} ({artist_genre})")                                              # adds matching artists to the bottom copying Apple's relevance order


def display_releases(event = None):                                     # Displays the latest release, discography, and "appears on" section of an artist's page | 'None' makes this input optional so if the button sends nothing python does not crash
    selected_artist = matching_artists_listbox.curselection()           # from my understanding this basically asks tkinter which result is currently being hovered over
    if not selected_artist:                                             # prevents a crash if a user clicks off the search result before selecting something
        return
    
    chosen_artist = artist_dict[selected_artist[0]]                     # retrieves the matching artist dictionary
    artist_id = chosen_artist.get("artistId")
    artist_name = chosen_artist.get("artistName", "Unknown Artist")

    for widget in results_frame.winfo_children():                      # clears anything displayed in the results section | uses tkinter's widget info children method which returns a list of every widget inside results_frame
        widget.destroy()
    images_save.clear()
    canvas.yview_moveto(0)                                             # resets view back to the top once a new artist is picked

    ttk.Label(                                                         ### displays the searched for artist at the top 
        results_frame,
        text = f"Artist Name: {artist_name}",
        font = ("Calibri", 16, "bold"),
    ).pack(anchor = "w", pady = (5, 10))

    domain_itunes = "itunes" + ".apple.com"                                                         ### Retrieves all releases corresponding with the artist ID
    lookup_url = "https://" + domain_itunes + "/lookup"
    lookup_data = request_big_apple(
        lookup_url,
        {"id": artist_id, "entity": "album", "limit": 200}                                          # 200 is apple's limit
    )

    if isinstance(lookup_data, str):                                                                # if an error string is returned, this pop-up will show up
        messagebox.showerror("Unfortunately there was an error with your search", lookup_data)
        return
    
    artist_releases = []
    artist_collection_ids = []                                                                      # saves the artist's own collection ID's. This is necessary to avoid duplicates showing up later in the "appears on" section

    for item in lookup_data.get("results", []):                                                     # used to separate releases from info dictionary
        if item.get("wrapperType") == "collection":                                                 # filters out the profile summary keeping only music releases
            artist_releases.append(item)                                                            # adds data into the artist release list
            artist_collection_ids.append(item.get("collectionId"))                                  # saves data into the collection ids list

    artist_releases.sort(key = lambda x: x.get("releaseDate", ""), reverse = True)                  # .sort rearranges all dictionaries inside artist_releases. Key tells .sort which value to look at when comparing two releases. X represents one dictionary at a time and retrieves its date for comparison. Reverse = True flips the order to newest first

    if len(artist_releases) != 0:                                                                   ### Searches for and creates Item 1 from the project brief
        latest_release = artist_releases[0]
        latest_release_category = filter_release_type(latest_release)

        ttk.Label(                                                                                  # Specifies the frame for the latest release
            results_frame,
            text = "1. Here is the latest release to date",
            font = ("Calibri", 13, "bold"),
        ).pack(anchor = "w", pady = (5, 4))

        create_release_frame(                                                                       # Calls the function that creates the frame
            results_frame,
            latest_release,
            f"This release can be found under {latest_release_category} on the artist's profile"
        )

    filter_select = filter_dropdown.get()                                                           ### Filters search results between Albums, EPs, or Singles based on user input (item 2 from the project brief)
    filtered_releases = []

    for release in artist_releases:
        release_type = filter_release_type(release)
        if filter_select == "All" or release_type == filter_select:                                 # This filters the discography based on which option was picked by user
            filtered_releases.append(release)

    ttk.Label(                                                                                      # Specifies the frame for the requested release type
        results_frame,
        text = f"2. Here is the artist's discography filtered as per your input: {filter_select}",
        font = ("Calibri", 13, "bold"),
    ).pack(anchor = "w", pady = (15, 4))

    if len(filtered_releases) == 0:                                                                 # If an artist has eg. no EPs this will stop a crash if a user looks for EPs under that artist
        ttk.Label(
            results_frame,
            text = "Unfortunately no releases by this artist match your selected category."
        ).pack(anchor = "w")
    else:
        for release in filtered_releases:
            release_type = filter_release_type(release)
            release_tracks = release.get("trackCount", 0)

            create_release_frame(
                results_frame,
                release,
                f"Release Type: {release_type} | Number of Tracks: {release_tracks}"
            )

    domain_itunes = "itunes" + ".apple.com"                                                            ### Sets up the search for the appears on portion of the programme
    lookup_url = "https://" + domain_itunes + "/search"
    appears_on_data = request_big_apple(
        lookup_url,
        {"term": artist_name, "entity": "song", "limit": 200}
    )
    if isinstance(appears_on_data, str):                                                            # in the event of an error string, this pop-up will show
        messagebox.showerror("There was an error with locating the 'appear on' data", appears_on_data)
        return
    
    appears_on_releases = {}
    artist_name_lower = artist_name.lower()                                                         # converts the entered string into lowercase for appears on search

    for song in appears_on_data.get("results", []):                                                 # searches for songs the artist is credited on
        collection_id = song.get("collectionId")

        if not collection_id:                                                                       # skips songs without collection IDs
            continue
        elif collection_id in artist_collection_ids:                                                # skips if the song appears in the artist's own discography, avoiding doubles
            continue
        elif collection_id in appears_on_releases:                                                  # skips if this release was already added to the "appears on" section
            continue
        
        credit_artist = song.get("artistName", "").lower()                                          # checks that the artist is actually credited on the song
        credit_title = song.get("trackName", "").lower()                                            # checks that the artist is actually credited in the song title

        if artist_name_lower in credit_artist:                                                      # checks artist credit line underneath song title. If found it gets saved and moves on
            appears_on_releases[collection_id] = song
        elif artist_name_lower in credit_title:                                                     # checks song title for artist name if nothing was found underneath
            appears_on_releases[collection_id] = song
    
    appears_on_sorted = list(appears_on_releases.values())                                          # extracts dictionary so python can sort them by date
    appears_on_sorted.sort(key = lambda x: x.get("releaseDate", ""), reverse = True)                # lets python organise the dictionary from newest to oldest release using lambda x

    ttk.Label(                                                                                      # creates the frame for the appears on section
        results_frame,
        text = f"3. Here is a list of other work {artist_name} appears on:",
        font = ("Calibri", 13, "bold")
    ).pack(anchor = "w", pady = (15, 4))

    if len(appears_on_sorted) == 0:                                                                 # returns a string if there is no work in the "appears on" section
        ttk.Label(
            results_frame,
            text = "This artist does not appear on any other work besides their own"
        ).pack(anchor = "w")
    else:                                                                                           # otherwise when work is found this states which type of release it is as well as the track amount
        for item in appears_on_sorted:
            release_type = filter_release_type(item)
            track_amount = item.get("trackCount", 0)

            if release_type in ("Album", "EP"):                                                     # only shows number of tracks if the release is an Album or EP
                label_appears_on = f"Release Type: {release_type} | Number of Tracks: {track_amount}"
            else:
                label_appears_on = f"Release Type: {release_type}"
            
            create_release_frame(results_frame, item, label_appears_on)                             # actually creates the frame
            

# BUILD UI              (the wall)
ui = tk.Tk()
ui.title("Artist Release Finder (Itunes Search API)")
ui.geometry("815x640")

# Search Functionality  (uBSk&w729(j%--)mKL4a@      9)9maw
search_bar = ttk.Frame(ui, padding = 10)                            # creates the frame for the search bar
search_bar.pack(fill = "x")

ttk.Label(                                                              # creates and positions the search bar
    search_bar,
    text = "Waiting for an Artist Name: "
).pack(side = "left")

search_entry = ttk.Entry(search_bar, width = 28)                        # applies a function to the search bar and calls artist_search function
search_entry.pack(side = "left", padx = 6)
search_entry.bind(chr(60) + "Return" + chr(62), artist_search)              # chr60 = < and chr62 = >

ttk.Label(                                                              # creates filter dropdown
    search_bar,
    text = "Filter Release Type: "
).pack(side = "left", padx = (10, 4))

filter_dropdown = ttk.Combobox(                                         # actually makes the dropdown
    search_bar,
    values = ["All", "Album", "EP", "Single"],                       # different selectable items
    state = "readonly",                                                 # locks the "search bar" so nothing can be typed. only the preset values can be selected
    width = 10
)

filter_dropdown.set("All")                                              # defaults the filter to "All" setting
filter_dropdown.pack(side = "left")
filter_dropdown.bind(chr(60) * 2 + "ComboboxSelected" + chr(62) * 2, display_releases)         # applies function to the filter dropdown and calls display_releases function

ttk.Button(                                                             # creates the search button
    search_bar,
    text = "Go",
    command = artist_search
).pack(side = "left", padx = 8)


# Selection Box         (909! Jnad*() frk3#7-) bl, gl
selection_box = ttk.LabelFrame(                                         # creates a widget to pick between artists with matching or similar names
    ui,
    text = "Matching Artist Name Selection",
    padding = 5
)
selection_box.pack(
    fill = "x",                                                         # fills the widget to match the length of the UI window
    padx = 10,
    pady = (0, 8)
)

matching_artists_listbox = tk.Listbox(selection_box, height = 4)
matching_artists_listbox.pack(fill = "x")
matching_artists_listbox.bind(chr(60) * 2 + "ListboxSelect" + chr(62) * 2, display_releases)


# Results Area          (&mebs()(jnc#^:)Lz) "waK$[;pl]"
scroller = ttk.Frame(ui)                                                # creates a scrollable area for the user to view the search results
scroller.pack(
    fill = "both",                                                        # fills the area to both the x and y limits of the window
    expand = "true",                                                      # gives all leftover space to the scroll window
    padx = 10,
    pady = (0, 10)
)

canvas = tk.Canvas(scroller)                                            # creates the scrollbar itself
scrollbar = ttk.Scrollbar(
    scroller,
    orient = "vertical",                                                # orients the scrollbar to be vertical
    command = canvas.yview
)

results_frame = ttk.Frame(canvas)                                       # creats a frame inside the canvas to hold the different covers
results_frame.bind(
    chr(60) + "Configure" + chr(62),
    lambda e: canvas.configure(scrollregion = canvas.bbox("all"))       # basically an automatic resize function that calculates how far the scrollbar can scroll when new covers are added or removed
)

canvas.create_window(
    (0, 0),                                                             # creates an embedded slot inside canvas to hold results_frame and is anchored to the top left
    window = results_frame,
    anchor = "nw"
)
canvas.configure(yscrollcommand = scrollbar.set)                        # connects canvas to the scrollbar widget. completes the link started earlier with "command = canvas.yview"

canvas.pack(
    side = "left",                                                      # positions scrollable canvas so covers have space
    fill = "both",
    expand = True
)
scrollbar.pack(
    side = "right",                                                     # positions scrollbar
    fill = "y"
)

def trackpad_scroll(event):                                             # lets user scroll using the trackpad
    canvas.yviewscroll(-1 * event.delta, "units")

canvas.bind_all(chr(60) + "MouseWheel" + chr(62), trackpad_scroll)

# START APP             (this took way too long, but was a great assignment and taught me a lot)
ui.mainloop()

""" fair word of advice, for established artists with larger discographies 
I've experienced loading times go well over 10 seconds so pls be patient
I have literally no idea how to even approach fixing that """