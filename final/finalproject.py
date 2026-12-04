# Brief:
"""
Make a programme that lets you search for an artist through spotify's API and provides the following:
1. Latest Release to date
2. Albums (from latest to earliest release)
3. EPs (from latest to earliest release)
4. Singles (from latest to earliest release) 
5. Works listed under the "Appears on" section (from latest to earliest release)
"""

# Requirements & Preferences:
"""
- Spotify API converted to dictionary
- A programme that relates the user's input to an artist page and is preferably not case sensitive
- Ideally but not necessarily has selectable search results show up in case there are multiple artists 
  with the same name or if something is mis-spelled, allowing room for error
- Upon selecting an artist the programme should filter items 1-5 in a coherent, ordered, and legible manner
- Before displaying items 1-5 the programme should display which artist was searched for
- Item 1 should display just under the artist name with fitting headlines indicating release name, date,
  and cover. Additionally under which category this release appears on the artist page should be indicated
- Items 2-5 should be in order including release name, date, and cover art
    - Items 2 and 3 should indicate how many tracks are on the record
    - Item 5 should not distinguish but label which releases are albums, EPs, or singles
    - Item 5 should indicate how many tracks are on each album and EP
"""

# Considerations:
""" 
- Not sure how to make sure that the API can actually reference the artist page specifically
- Not sure best approach to filtering within API and then sorting it into categories
- UI would be great if it is neat and layed out but if things don't work out keep it simple
 """