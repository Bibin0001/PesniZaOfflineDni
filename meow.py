import yt_dlp
import sys
import os
from yt_dlp import YoutubeDL



#It would be nice to make a class that does this shit but later :)
# It downloads an MP3 song for now, make it also to download the image of the video 
# it will be cool and badss  ;dd
def download_song(url, path_to_save, embed_image=True):
    opts = {
        'format': 'bestaudio/best',
        'writethumbnail': embed_image,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': f'{path_to_save}/%(title)s.%(ext)s',
    }
    with yt_dlp.YoutubeDL(opts) as ydl:
        ydl.download([url])



def read_to_download(download_file):

    with open(download_file, "r") as f:
        links_and_playlist_names = f.read().split("\n")
        return links_and_playlist_names 


def get_playlist_songs(url):

    ydl_opts = {
        'skip_download': True,
        'extract_flat': True,     # flat extraction: don't fetch full entries
        'dump_single_json': True, # return a single JSON object for the playlist
        'quiet': True,
    }

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        entries = info.get('entries', [])
        urls = [entry['url'] for entry in entries if 'url' in entry]
        # info will be a dict. For playlists, info['entries'] is a list of entry dicts.
        return urls

def download_playlist(playlist_url, playlist_name):
    full_path = path + playlist_name
    exists = os.path.isdir(full_path)
    if not exists:
        print("Creating dir for playlist at ", full_path)
        os.mkdir(path + playlist_name)

    songs = get_playlist_songs(playlist_url)

    print(f"Downloading all songs from {playlist_name} ...")
    for song in songs:
        try: 
            download_song(song, full_path)
        except Exception as e:
            print(f" Failed to download {song}: {e}")

def sendHEEEELP():
    print("Heylo, I can download songs but I have som flwags u need to knw:3")
    print("-playlst If u want to download a single plssts or a lot of plsts") 
    print("-song If u want to download a single song or a lot of songs")
    print("-src If u want to download from a link, or u can add a lot of links in a file")
    print("The file has to be link\nlink\nlink, u get da idea, otherwise it fucks up")
    print("-fpth Where the song to be saved (default is ./music") 
    exit()



commandz = {
        "-src": 0,
        "-fpth": "./music",
        "-imageOnSongs": False
}
povedenie = {
        "fileOrLink": False,
}



def check_source(source):
    if source.endswith(".txt"):
        povedenie["fileOrLink"] = "f"
        return 0
    if source.startswith("http"):
        povedenie["fileOrLink"] = "l"
        return 0
    return sendHEEEELP()


if __name__ == "__main__":
    path = "./music"
    download_file = "./to_download.txt"
    playlists = read_to_download(download_file)
    argumentz = sys.argv
    if not argumentz:
        sendHEEEELP()



    args = dict(zip(argumentz, argumentz[1:] + [None]))
    print(args)
    source_to_downlod = args.get("-src") # tuka chekva dali e file ili link trqq se sloji v druga funkciq
    check_source(source_to_downlod)

    download_song(source_to_downlod, path)   





#    for arg in argumentz:
#        if arg in commandz.keys():
#          commandz[arg]= argumentz[argumentz.index(arg)+1] 


    exit()


    for playlist in playlists:
        if playlist:
            playlist_url, playlist_name = playlist.split(" ")
            print(playlist_url, playlist_name)
            download_playlist(playlist_url, playlist_name)



#downloadSongs.py -link link -type songs /playlist 
   # downloadSongs.py - -fpth


    #restart_program

