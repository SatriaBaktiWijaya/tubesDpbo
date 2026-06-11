package tubes.model;

/**
 * Class Staff merepresentasikan pegawai.
 * Merupakan perantara dari User untuk Admin dan Marketing.
 */
public class Staff extends User {
    protected String jabatan; // Posisi kerja

    public Staff(int userId, String nama, String email, String password, String role, String jabatan) {
        super(userId, nama, email, password, role);
        this.jabatan = jabatan;
    }

    public void updateData(String jabatan) {
        this.jabatan = jabatan;
    }

    public String getJabatan() { return jabatan; }
}