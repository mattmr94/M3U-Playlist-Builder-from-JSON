from tinytag import TinyTag
from pathlib import Path
import json
import glob
import time

start_time = time.perf_counter()
counter = 0

def check_main_artist_folder(artist_name, track_name):

    files = glob.glob(f"D:/Music/Music/{artist_name}/**/*.m*", recursive=True)
    for music_file in files:
        try:
            with open(music_file, 'r', encoding='utf-8') as f:
                if track_name in music_file.lower():
                    actual_file = music_file
                    return actual_file
        except FileNotFoundError:
            pass
        except PermissionError:
            pass
        except UnicodeDecodeError:
            print("Unicode error")
        except Exception as e:
            print(e)
    else:
        return("Song not found. Womp womp.")
            
def check_various_artists_folder(track_name):
    
    files = glob.glob(f"D:/Music/Music/Various Artists/**/*.m*", recursive=True)    
    for music_file in files:
        try:
            with open(music_file, 'r', encoding='utf-8') as f:
                if track_name in music_file.lower():
                    actual_file = music_file
                    return actual_file
        except FileNotFoundError:
            pass
        except PermissionError:
            pass
        except UnicodeDecodeError:
            print("Unicode error")
        except Exception as e:
            print(e)
    else:
        return("Song not found. Womp womp.")

def check_lossless_folder(artist_name, track_name):

    files = glob.glob(f"D:/Music/Lossless/{artist_name}/**/*.flac", recursive=True)
    for music_file in files:
        try:
            with open(music_file, 'r', encoding='utf-8') as f:
                if track_name in music_file.lower():
                    actual_file = music_file
                    return actual_file
        except FileNotFoundError:
            pass
        except PermissionError:
            pass
        except UnicodeDecodeError:
            print("Unicode error")
        except Exception as e:
            print(e)
    else:
        return("Song not found. Womp womp.")

with open('output2.json', 'r') as f:
    playlist_json = json.load(f)

for runs in range(3000):
    try:
        track_name = playlist_json[counter]['Track Name'].split(" (",1)[0]
        album_name = playlist_json[counter]['Album Name'].split(" (",1)[0]
        artist_name = playlist_json[counter]['Artist Name(s)'].split(";",1)[0]
        added_at = playlist_json[counter]['Added At']

        with open("tracking_songs_attempted.txt", 'a') as log_file:
            log_file.write(f"Attempting to find {track_name} by {artist_name} from {album_name}" + "\n")

        first_path_check = Path(f"D:/Music/Music/{artist_name}")
        second_path_check = Path(f"D:/Music/Music/The {artist_name}")

        if first_path_check.is_dir():
            # print("followed first path")
            music_file = check_main_artist_folder(artist_name=artist_name, track_name=track_name)
            if music_file == "Song not found. Womp womp.":
                music_file = check_main_artist_folder(artist_name="The " + artist_name, track_name=track_name)
                if music_file == "Song not found. Womp womp.":
                    music_file = check_lossless_folder(artist_name=artist_name, track_name=track_name)
                    if music_file == "Song not found. Womp womp.":
                         music_file = check_various_artists_folder(track_name=track_name)
        # elif second_path_check.is_dir():
            # print("followed 2nd path")
            # music_file = check_main_artist_folder(artist_name="The " + artist_name, track_name=track_name)
        # else:
        #     print("followed C path")
        #     music_file = check_various_artists_folder(track_name=track_name)


        #I need to add a better way to fall back to the Various Artists. Maybe then it takes the album name into account to speed it up?

        if music_file == "Song not found. Womp womp.":
            print("Song not found. Womp womp and once again, womp.")
            with open("missed_songs.txt", 'a') as missed_songs:
                missed_songs.write(f"Missed {track_name} by {artist_name} from {album_name}, position {counter}" + "\n")
        # print(music_file)
        music_data = TinyTag.get(music_file)
        print(f"Title: {music_data.title} | ", f"Artist: {music_data.artist} | ", f"Album: {music_data.album}", f"#{counter}")

        with open("./test_list.m3u", 'a') as m3u_file:
            m3u_file.write(f"#EXTINF:{music_data.duration:.0f},{music_data.artist} - {music_data.title}" + "\n")
            m3u_file.write(music_file + "\n")
        with open("tracking_songs_actual.txt", 'a') as log_file2:
            log_file2.write(f"Successfully added {track_name} by {artist_name} from {album_name}" + "\n")
    except Exception as e:
        print(e)

    counter += 1


end_time = time.perf_counter()
elapsed_time = end_time - start_time
print(f"Execution time: {elapsed_time:.4f} seconds")
