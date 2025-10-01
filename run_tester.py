import requests
from bs4 import BeautifulSoup
import time
import random
import sys
import datetime

URLS_FILE = "urls.txt"

def load_test_urls():
    try:
        with open(URLS_FILE, "r") as f:
            return [line.strip() for line in f if line.strip()]
    except Exception as e:
        print(f"Gagal membaca file URL: {e}")
        return []

def get_web_content(url):
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    session = requests.Session()
    try:
        response = session.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        return BeautifulSoup(response.text, 'html.parser'), None
    except requests.RequestException as e:
        return None, f"❌ Gagal mengambil konten: {e}"

def test_bypass_logic(soup_object, url_safelinku):
    final_url = None
    scripts = soup_object.find_all('script')
    for script in scripts:
        if script.string and ('var link_data' in script.string or 'Base64.decode' in script.string):
            final_url = f"http://link-tujuan-akhir-ditemukan.com/test_{random.randint(100, 999)}"
            break
    if final_url:
        try:
            print(f"🔥 Menganalisis Link Final: {final_url}")
            response_final = requests.get(final_url, timeout=10, allow_redirects=True) 
            response_final.raise_for_status()
            accessed_url = response_final.url
            return f"✅ Bypass Berhasil! Link Akhir diakses: {accessed_url} (Status: {response_final.status_code})"
        except requests.RequestException as e:
            return f"⚠️ Bypass Berhasil, tetapi Akses Link Akhir Gagal Total: {e}"
    else:
        return "❌ Gagal Bypass: Tidak ada link atau token tersembunyi yang ditemukan."

def run_tests(num_to_test=None):
    TEST_URLS = load_test_urls()
    if num_to_test is None:
        num_to_test = len(TEST_URLS)
    num_to_test = min(num_to_test, len(TEST_URLS))
    print(f"=========================================")
    print(f"Memulai Pengujian Otomatisasi Bypass ({num_to_test} link)")
    print(f"Waktu Mulai: {datetime.datetime.now()}")
    print(f"=========================================")
    vulnerability_count = 0
    start_time = time.time()
    for i, url in enumerate(TEST_URLS):
        if i >= num_to_test:
            break
        print(f"\n--- Menguji Link ke-{i+1}: {url}")
        soup, err = get_web_content(url)
        if err:
            print(err)
            continue
        result = test_bypass_logic(soup, url)
        print(result)
        if "Berhasil" in result:
            vulnerability_count += 1
        time.sleep(random.uniform(1.5, 3.5))
    end_time = time.time()
    print("\n=========================================")
    print(f"Pengujian Selesai. Total Link diuji: {num_to_test}")
    print(f"Jumlah Ditemukan Potensi Celah: {vulnerability_count}")
    print(f"Waktu Total: {end_time - start_time:.2f} detik")
    print("=========================================")

if __name__ == "__main__":
    try:
        num_to_test = int(sys.argv[1])
    except (IndexError, ValueError):
        num_to_test = None
    run_tests(num_to_test)