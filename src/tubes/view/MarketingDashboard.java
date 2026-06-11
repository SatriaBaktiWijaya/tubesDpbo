package tubes.view;
import javax.swing.*;
import java.awt.*;
import tubes.model.*;

/**
 * MarketingDashboard digunakan oleh staff Marketing 
 * untuk memasukkan Order pesanan dari pelanggan.
 */
public class MarketingDashboard extends JFrame {
    private Marketing marketing;

    public MarketingDashboard(Marketing marketing) {
        this.marketing = marketing;
        setTitle("Marketing Dashboard - " + marketing.getNama());
        setSize(500, 300);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null);

        JPanel panel = new JPanel(new GridLayout(4, 2, 10, 10));
        panel.setBorder(BorderFactory.createEmptyBorder(20, 20, 20, 20));

        panel.add(new JLabel("Customer ID (Contoh: 3):"));
        JTextField cidField = new JTextField();
        panel.add(cidField);

        panel.add(new JLabel("Deskripsi Pesanan:"));
        JTextArea descArea = new JTextArea();
        panel.add(new JScrollPane(descArea));

        JButton inputBtn = new JButton("Input Order");
        inputBtn.addActionListener(e -> {
            try {
                int cid = Integer.parseInt(cidField.getText());
                Customer target = null;
                
                // Mencari apakah customer ID terdaftar
                for (User u : DataStore.users) {
                    if (u instanceof Customer && u.getUserId() == cid) target = (Customer) u;
                }
                
                if (target != null) {
                    Order o = marketing.inputOrder(target, descArea.getText());
                    JOptionPane.showMessageDialog(this, "Order Berhasil Dimasukkan! Order ID: " + o.getOrderId());
                } else {
                    JOptionPane.showMessageDialog(this, "Customer tidak ditemukan!");
                }
            } catch(Exception ex) { JOptionPane.showMessageDialog(this, "Error input data"); }
        });

        panel.add(new JLabel());
        panel.add(inputBtn);
        add(panel);
        
        // Menu bar untuk logout
        JMenuBar mb = new JMenuBar();
        JMenu menu = new JMenu("Account");
        JMenuItem logout = new JMenuItem("Logout");
        logout.addActionListener(e -> {
            dispose();
            new LoginFrame().setVisible(true);
        });
        menu.add(logout);
        mb.add(menu);
        setJMenuBar(mb);
    }
}