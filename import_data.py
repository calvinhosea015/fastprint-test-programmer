import os
import django
import requests
import hashlib
from datetime import datetime

# 1. Setup Django Environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fastprint_test.settings')
django.setup()

from inventory.models import Produk, Kategori, Status

def get_credentials():
    now = datetime.now()
    
    # Let's try the EXACT format: Day (2 digits) - Month (2 digits) - Year (2 digits)
    # If today is Jan 28, 2026, this will be 28-01-26
    day = now.strftime('%d')
    month = now.strftime('%m')
    year = now.strftime('%y') # This will be '26'
    
    # TRY THIS FIRST: Match the example's Year suffix (C21)
    # The prompt says: "username akan berubah2 mengikuti waktu server"
    # But often these test servers are set to a specific "current" year like 21.
    
    password_raw = f"bisacoding-{day}-{month}-{year}"
    password_md5 = hashlib.md5(password_raw.encode()).hexdigest()
    
    # Try C21 first, if it fails, we will try C26 in the next run
    username = f"tesprogrammer{day}{month}{year}C18" 
    
    print(f"DEBUG: Trying Username: {username}")
    print(f"DEBUG: Trying Password Raw: {password_raw}")
        
    return username, password_md5

def fetch_and_save():
    username, password = get_credentials()
    url = "https://recruitment.fastprint.co.id/tes/api_tes_programmer"
    
    # Requirement HINT: Cek header
    headers = {
        'Content-Type': 'application/x-www-form-urlencoded',
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
    }
    
    payload = {
        'username': username,
        'password': password
    }

    print(f"Connecting to API with user: {username}...")
    print(f"Using Password Raw: bisacoding-{datetime.now().strftime('%d-%m-%y')}")
    
    try:
        # Use data=payload for application/x-www-form-urlencoded
        response = requests.post(url, data=payload, headers=headers)
        
        # Check if the response is actually JSON
        try:
            response_data = response.json()
        except Exception:
            print(f"Response is not JSON. Status Code: {response.status_code}")
            print(f"Response Content: {response.text}")
            return

        if response_data.get('error') == 0:
            products_list = response_data.get('data', [])
            
            for item in products_list:
                kat_obj, _ = Kategori.objects.get_or_create(nama_kategori=item['kategori'])
                stat_obj, _ = Status.objects.get_or_create(nama_status=item['status'])
                
                Produk.objects.update_or_create(
                    id=item['id_produk'],
                    defaults={
                        'nama_produk': item['nama_produk'],
                        'harga': item['harga'],
                        'kategori': kat_obj,
                        'status': stat_obj
                    }
                )
            print(f"Successfully imported {len(products_list)} products!")
        else:
            print(f"API Error: {response_data.get('ket')}")

    except Exception as e:
        print(f"Failed to fetch data: {e}")

if __name__ == "__main__":
    fetch_and_save()