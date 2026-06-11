package tubes.model;

/**
 * Rincian harga tiap item pada sebuah invoice
 */
public class PaymentDetail {
    private int detailId;
    private String namaItem;
    private double harga;

    public PaymentDetail(int detailId, String namaItem, double harga) {
        this.detailId = detailId;
        this.namaItem = namaItem;
        this.harga = harga;
    }

    public String getNamaItem() { return namaItem; }
    public double getHarga() { return harga; }
}