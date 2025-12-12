
import hashlib
import requests
import os
import urllib.parse

IMAGES = [
    ("Colonel_Amirouche.jpg", "amirouche.jpg"),
    ("Abane_Ramdane.jpg", "abane.jpg"),
    ("Bâtiment_du_congrès_de_la_Soummame.JPG", "soummam_house.jpg"),
    ("Les_six_wilayas_de_l'ALN.(guerre_d'Algérie)_1958.jpg", "map_wilayas.jpg"),
    ("El_Moudjahid_(1957-1962).png", "el_moudjahid.png"),
    ("Abderahman_Mira_body_exposed_2.jpg", "mira.jpg"),
    ("National_Liberation_Army_Soldiers_(7).jpg", "soldiers.jpg")
]

BASE_URL = "https://upload.wikimedia.org/wikipedia/commons"
OUTPUT_DIR = "images"

if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

for wiki_filename, local_filename in IMAGES:
    try:
        # Calculate MD5
        filename_part = urllib.parse.unquote(wiki_filename).replace(' ', '_')
        # Wikipedia hashing uses the filename as is? No, it uses the filename with underscores usually.
        # Let's try to use the name as provided in the query which seems to match the Wiki Standard.
        
        md5 = hashlib.md5(filename_part.encode('utf-8')).hexdigest()
        url = f"{BASE_URL}/{md5[0]}/{md5[0:2]}/{filename_part}"
        
        print(f"Downloading {wiki_filename} from {url}...")
        
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            with open(os.path.join(OUTPUT_DIR, local_filename), 'wb') as f:
                f.write(response.content)
            print(f"Saved to {local_filename}")
        else:
            print(f"Failed to download {wiki_filename}: Status {response.status_code}")
            # Try alternate capitalizations or encodings if needed?
            # Creating a fallback without special chars if it fails might be complex.
            
    except Exception as e:
        print(f"Error downloading {wiki_filename}: {e}")

