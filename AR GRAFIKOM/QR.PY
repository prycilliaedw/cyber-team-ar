import qrcode
from PIL import Image

def buat_qr_hiro():
    # 1. Tentukan link website WebAR Anda
    # Ganti dengan URL hosting proyek Anda (misal: GitHub Pages atau Vercel)
    link_webar = "https://alamat-website-ar-anda.com" 
    
    # 2. Konfigurasi QR Code dengan tingkat koreksi error tinggi (High)
    # Ini penting agar QR tetap bisa dibaca meskipun bagian tengahnya tertutup marker
    qr = qrcode.QRCode(
        version=6,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(link_webar)
    qr.make(fit=True)

    # Ubah QR menjadi gambar berformat RGB
    qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')
    qr_width, qr_height = qr_img.size

    # 3. Buka gambar marker Hiro yang sudah Anda siapkan
    try:
        hiro_img = Image.open("hiro_marker.png").convert('RGB')
    except FileNotFoundError:
        print("Error: File 'hiro_marker.png' tidak ditemukan.")
        print("Pastikan Anda sudah menyimpan gambar marker Hiro di folder yang sama dengan skrip ini.")
        return

    # 4. Hitung ukuran marker Hiro agar proporsional di tengah QR (sekitar 25% dari total QR)
    logo_size = int(qr_width * 0.25)
    hiro_resized = hiro_img.resize((logo_size, logo_size), Image.Resampling.LANCZOS)

    # 5. Buat bingkai putih (Quiet Zone) di sekeliling Hiro agar polanya tidak tabrakan dengan QR
    border_size = int(logo_size * 0.15)
    total_logo_size = logo_size + (2 * border_size)
    
    logo_box = Image.new("RGB", (total_logo_size, total_logo_size), "white")
    logo_box.paste(hiro_resized, (border_size, border_size))

    # 6. Tempelkan logo box tepat di tengah-tengah QR Code
    pos_x = (qr_width - total_logo_size) // 2
    pos_y = (qr_height - total_logo_size) // 2
    qr_img.paste(logo_box, (pos_x, pos_y))

    # 7. Simpan hasil akhir
    nama_output = "qr_hiro_qris_style.png"
    qr_img.save(nama_output)
    print(f"Sukses! Gambar berhasil dibuat dengan nama: {nama_output}")

if __name__ == "__main__":
    buat_qr_hiro()