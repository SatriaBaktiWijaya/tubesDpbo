package tubes.model;

/**
 * Menyimpan data file lampiran (gambar/dokumen).
 */
public class Attachment {
    private int fileId;
    private String fileName;

    public Attachment(int fileId, String fileName) {
        this.fileId = fileId;
        this.fileName = fileName;
    }

    public void upload() {
        // Dummy upload implementation
    }
    public String getFileName() { return fileName; }
}