package tubes.model;

/**
 * Class QRCode menyimpan kode unik referensi tracking dan URL gambarnya.
 */
public class QRCode {
    private String code; // Contoh: QR-TRACK-1
    private String url;  // URL API eksternal yang merender gambar QR

    public QRCode(String code, String url) {
        this.code = code;
        this.url = url;
    }

    public String getCode() { return code; }
    public String getUrl() { return url; }
}