import requests
import sys

# Function to find tracks
def find_songs(artist, limit = 15):
    url = "https://itunes.apple.com/search?"
    params = {
        "media":"music",
        "limit": limit,
        "term": artist
    }
    try:
        response = requests.get(url, params = params)
        response.raise_for_status()
        data = response.json()
        return data.get("results",[])
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        sys.exit(1)

# The process of the script
def main():
    if len(sys.argv) != 3:
        print("Usage: python main.py <artist_name> <track_limit>")
        sys.exit(1)

    # User enter input as CLA
    artist = sys.argv[1]
    try:
        limit = int(sys.argv[2])
    except ValueError:
        print(f"Please enter an number for the track limits")
        sys.exit(1)
    artist_songs = find_songs(artist, limit)

    # If no sons found
    if not artist_songs:
        print(f"No tracks found")
        return

    # Output
    print(f"The top {limit} songs of {artist}: ")
    for song in artist_songs:
        print(f"- {song.get('trackName')}")


if __name__ == "__main__":
    main()

