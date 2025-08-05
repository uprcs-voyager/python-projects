import sys
from time import sleep
import time
import pygame
import re




# def print_lyrics():
#     lines = [
#         ("\nIt might not be", 0.08, False),
#         ("The right time",0.08, False),
#          ("I might not be",0.08, False),
#         ("The right one",0.08, False),
#         ("But there's something about us I want to say", 0.07, False),
#         ("'Cause there's something between us anyway", 0.07, False),
#         ("that I've made up my mind", 0.08, False),
#         ("I hope you feel what I felt", 0.11, False),
#         ("when you shattered my soul", 0.08, False),
#         ("'Cause you were cruel and I'm a fool", 0.08, False),
#         ("So, please let me go", 0.08, True),

#         ("But I love you so", 0.13, False),
#         ("please let me go", 0.13, True),
#         ("I love you so ", 0.13, False),
#         ("please let me go", 0.13, True),
#         ("I love you so ", 0.13, False),
#         ("please let me go", 0.13, True),
#         ("I love you so ", 0.13, False)
#     ]

#     delays = [0.8, 0.8, 0.85, 0.9, 0.8, 10, 0.5, 2.7, 
#               1, 0.8, 1, 0.8, 1.1, 0.8, 5]

#     for i, (line, char_delay, is_colored) in enumerate(lines):
#         if is_colored:
#             print("\033[91m", end='')  

#         for char in line:
#             print(char, end='')
#             sys.stdout.flush()
#             sleep(char_delay)

#         if is_colored:
#             print("\033[0m", end='')  

#         time.sleep(delays[i])
#         print('')

# print_lyrics()



# automated
nama_file_lagu = "mp3_files/CYBERPUNK 2077 SOUNDTRACK - I REALLY WANT TO STAY AT YOUR HOUSE by Rosa Walton & Hallie Coggins.mp3"
nama_file_lrc = "lrc_files/I Really Want to Stay at Your House.lrc"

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
    
    offset = -0.15 # Mari kita mulai dari nol untuk tes ini
    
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
            
            # DEBUG: Cetak waktu lagu dan waktu target lirik berikutnya secara real-time
            print(f"achieved: {current_time:.2f}s  |  Target : {target_time:.2f}s", end='\r')
            
            if current_time >= target_time:
                # Cetak lirik di baris baru, beri spasi agar menimpa baris timer
                print(f"\n\n{timed_lyrics[lyrics_index][1]}")
                lyrics_index += 1
        
        time.sleep(0.01)

    print("\nfarewell")
    pygame.quit()
#  more updates to come...
    
                    