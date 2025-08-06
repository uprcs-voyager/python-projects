import sys
from time import sleep
import time
import pygame
import re




# preparing the files
nama_file_lagu = "Synced_lyrics\mp3_files\CYBERPUNK 2077 SOUNDTRACK - I REALLY WANT TO STAY AT YOUR HOUSE by Rosa Walton & Hallie Coggins.mp3"
nama_file_lrc = "Synced_lyrics\lrc_files\I Really Want to Stay at Your House.lrc"

#parsing file 
def parse_lrc(file_path) : 
    lyrics = []
    regex = r"\[(\d{2}):(\d{2})\.(\d{3})\](.*)" # menit, detik, milidetik

    try :
        with open(file_path, 'r', encoding= 'utf-8') as f :
            for line in f :
                match = re.match(regex, line)
                if match :
                    menit, detik, milidetik, teks = match.groups()

                    if ":" not in teks and teks.strip() :
                        waktu = int(menit) * 60 + int(detik) + int (milidetik) / 1000.0
                        lyrics.append((waktu, teks.strip()))
    
    except FileNotFoundError :
        print(f"error: file '{file_path}' tidak ditemukan")
        return None
    
    lyrics.sort()
    return lyrics

    # main part
if __name__ == "__main__":
    timed_lyrics = parse_lrc(nama_file_lrc)
    if not timed_lyrics:
        print("neieien")
        exit()
    
    offset = -0.15
    
    pygame.init()
    pygame.mixer.init()
    
    try:
        pygame.mixer.music.load(nama_file_lagu)
        print(f"Sedang memutar: {nama_file_lagu}")
        pygame.mixer.music.play()
    except pygame.error:
        print(f"Waduw file lagu {nama_file_lagu} tidak ketemu")
        exit()
        
    lyrics_index = 0

    while pygame.mixer.music.get_busy():
        current_time = pygame.mixer.music.get_pos() / 1000.0

        if lyrics_index < len(timed_lyrics):
            target_time = timed_lyrics[lyrics_index][0] + offset
            
            # DEBUG: print the current time of the song and the target time in real time
            print(f"achieved: {current_time:.2f}s  |  Target : {target_time:.2f}s", end='\r') # make this line a comment to only show the lyrics
            
            if current_time >= target_time:
                # printing the lyrics in new line and adding spaces to override the timer line
                print(f"\n\n{timed_lyrics[lyrics_index][1]}")
                lyrics_index += 1
        
        time.sleep(0.01)

    print("\nfarewell")
    pygame.quit()
    
#  more updates to come...
    
                    