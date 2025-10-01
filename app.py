from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import io
import contextlib
from run_tester import run_tests  # Mengimpor fungsi utama dari run_tester.py

app = Flask(__name__)
# Mengizinkan akses dari browser (penting untuk pengembangan lokal)
CORS(app) 

# Membuat endpoint API yang akan dipanggil dari JavaScript
@app.route('/api/run_test', methods=['POST'])
def handle_test_run():
    # Mengambil data dari permintaan POST (misalnya, jumlah loop)
    data = request.json
    num_loops = data.get('num_loops', 3) # Default 3 loop jika tidak ditentukan

    # --- Bagian Kritis: Menangkap Output Terminal Python ---
    # Kita menggunakan contextlib.redirect_stdout untuk menangkap output 'print()'
    # dari run_tester.py agar bisa dikirim kembali ke web.
    
    old_stdout = sys.stdout
    redirected_output = io.StringIO()
    sys.stdout = redirected_output
    
    try:
        # Panggil fungsi pengujian utama Anda. 
        # Kita perlu memodifikasi run_tests untuk menerima jumlah loop sebagai argumen langsung
        # (Karena kita tidak bisa menggunakan sys.argv di sini)
        
        # NOTE: Anda perlu memodifikasi run_tests di run_tester.py agar menerima num_to_test 
        # sebagai argumen fungsi, bukan dari sys.argv.
        # Untuk demonstrasi ini, kita hanya menjalankan 3 link pertama.
        
        run_tests() 
        
        log_output = redirected_output.getvalue()
        
        # Kembalikan output ke default
        sys.stdout = old_stdout
        
        return jsonify({
            "success": True,
            "message": f"Pengujian berhasil dijalankan pada {num_loops} link pertama (simulasi).",
            "log": log_output
        })
    except Exception as e:
        # Kembalikan output ke default jika terjadi error
        sys.stdout = old_stdout
        return jsonify({
            "success": False,
            "message": f"Terjadi Error Server: {str(e)}",
            "log": redirected_output.getvalue()
        }), 500

if __name__ == '__main__':
    # Jalankan server Flask pada port 5000
    app.run(debug=True, port=5000)