package tubes.model;

/**
 * Class User adalah Parent Class dari semua aktor dalam sistem.
 * Class ini menyimpan data umum dan method login yang diwarisi ke class lain.
 */
public abstract class User {
    protected int userId; // ID unik pengguna
    protected String nama; // Nama pengguna
    protected String email; // Email untuk login
    protected String password; // Password keamanan
    protected String role; // Peran: Admin, Marketing, atau Customer

    public User(int userId, String nama, String email, String password, String role) {
        this.userId = userId;
        this.nama = nama;
        this.email = email;
        this.password = password;
        this.role = role;
    }

    // Method untuk mengecek kecocokan email dan password
    public boolean login(String email, String password) {
        return this.email.equals(email) && this.password.equals(password);
    }

    public void logout() {
        // Implementasi logout bisa ditaruh di sisi GUI (View) dengan menutup frame
    }

    // Getter untuk atribut encapsulation
    public int getUserId() { return userId; }
    public String getNama() { return nama; }
    public String getEmail() { return email; }
    public String getPassword() { return password; }
    public String getRole() { return role; }
}