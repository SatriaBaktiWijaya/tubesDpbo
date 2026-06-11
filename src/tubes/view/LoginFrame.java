package tubes.view;
import javax.swing.*;
import java.awt.*;
import tubes.model.*;

/**
 * LoginFrame adalah layar utama untuk Autentikasi User.
 * Menghubungkan user dengan dashboard masing-masing.
 */
public class LoginFrame extends JFrame {
    public LoginFrame() {
        setTitle("Login - PT. Alexander Cipta Karya");
        setSize(300, 200);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null); // Menaruh window di tengah layar

        JPanel panel = new JPanel(new GridLayout(3, 2, 10, 10));
        panel.setBorder(BorderFactory.createEmptyBorder(20, 20, 20, 20));

        panel.add(new JLabel("Email:"));
        JTextField emailField = new JTextField();
        panel.add(emailField);

        panel.add(new JLabel("Password:"));
        JPasswordField passField = new JPasswordField();
        panel.add(passField);

        JButton loginBtn = new JButton("Login");
        loginBtn.addActionListener(e -> {
            String email = emailField.getText();
            String pass = new String(passField.getPassword());
            boolean found = false;

            // Mengecek apakah ada user di DataStore yang cocok
            for (User u : DataStore.users) {
                if (u.login(email, pass)) {
                    found = true;
                    dispose(); // Menutup layar login
                    
                    // Membuka dashboard sesuai Role (Polymorphism & Inheritance)
                    if (u instanceof Admin) new AdminDashboard((Admin) u).setVisible(true);
                    else if (u instanceof Marketing) new MarketingDashboard((Marketing) u).setVisible(true);
                    else if (u instanceof Customer) new CustomerDashboard((Customer) u).setVisible(true);
                    break;
                }
            }
            if (!found) JOptionPane.showMessageDialog(this, "Login Gagal! Email/Pass salah.");
        });

        panel.add(new JLabel());
        panel.add(loginBtn);
        add(panel);
    }
}