document.getElementById('downloadBtn').addEventListener('click', () => {
    const urlInput = document.getElementById('urlInput').value.trim();
    const format = document.getElementById('formatSelect').value;
    
    if (!urlInput) {
        showMessage('Harap masukkan link video terlebih dahulu!', 'error');
        return;
    }

    // Tampilkan animasi loading
    showMessage('Sedang memproses... Tunggu hingga file terunduh secara otomatis!', 'loading');

    // Link menuju server CMD Anda
    const apiUrl = `http://localhost:5000/download?url=${encodeURIComponent(urlInput)}&format=${format}`;
    
    // Cara paling ampuh: Memaksa browser membuka link tersebut. 
    // Karena backend kita sudah disetting 'as_attachment=True', browser otomatis akan mendownloadnya ke memori HP/Laptop.
    window.location.href = apiUrl;
    
    // Menghilangkan pesan loading setelah 4 detik
    setTimeout(() => {
        showMessage('Permintaan terkirim! Perhatikan pojok kanan atas browser atau folder Download Anda.', 'success');
    }, 4000);
});

function showMessage(text, type) {
    const statusEl = document.getElementById('statusMessage');
    statusEl.textContent = text;
    statusEl.className = type; 
    statusEl.classList.remove('hidden');
}