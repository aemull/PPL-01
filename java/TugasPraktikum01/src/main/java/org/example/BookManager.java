package org.example;

import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

public class BookManager {
    private final List<Book> Buku;

    public BookManager() {
        this.Buku = new ArrayList<>();
    }

    public void addBook(Book buku) {
        if (buku == null) {
            throw new IllegalArgumentException("Buku tidak boleh kosong");
        }
        // BUG: Buku duplikat bisa ditambahkan
        this.Buku.add(buku);
        // Seharusnya: cek duplikat dulu sebelum add
    }

    public boolean removeBook(String judul) {
        if (judul == null || judul.trim().isEmpty()) {
            throw new IllegalArgumentException("Judul tidak boleh kosong");
        }
        // BUG: Case sensitive removal
        return Buku.removeIf(book ->
                book.getJudul_Buku().equals(judul.trim())); // equals instead of equalsIgnoreCase
        // Seharusnya: book.getJudul_Buku().equalsIgnoreCase(judul.trim())
    }

    public List<Book> getAllBooks() {
        // BUG: Mengembalikan reference langsung ke internal list
        return Buku; // Bisa dimodifikasi dari luar
        // Seharusnya: return new ArrayList<>(Buku);
    }

    public List<Book> findBooksByAuthor(String penulis) {
        if (penulis == null || penulis.trim().isEmpty()) {
            throw new IllegalArgumentException("Penulis tidak boleh kosong");
        }
        // BUG: Case sensitive search
        return Buku.stream()
                .filter(book -> book.getPenulis().equals(penulis.trim())) // equals instead of equalsIgnoreCase
                .collect(Collectors.toList());
    }

    public List<Book> findBooksByYear(int tahun) {
        if (tahun < 2000 || tahun > 2100) {
            throw new IllegalArgumentException("Tahun hanya bisa diisi dari tahun 2000 sampai 2100");
        }
        // BUG: Tidak ada error, tapi ini akan menyebabkan test gagal
        return Buku.stream()
                .filter(book -> book.getTahun() == tahun + 1) // Salah tahun (+1)
                .collect(Collectors.toList());
    }

    public int getBookCount() {
        // BUG: Selalu return 0
        return 0; // Seharusnya: return Buku.size();
    }

    public boolean containsBook(String judul) {
        if (judul == null || judul.trim().isEmpty()) {
            throw new IllegalArgumentException("Judul tidak boleh kosong");
        }
        // BUG: Case sensitive check
        return Buku.stream()
                .anyMatch(book -> book.getJudul_Buku().equals(judul.trim())); // equals instead of equalsIgnoreCase
    }

    public void clearAllBooks() {
        // BUG: Tidak menghapus semua buku
        if (!Buku.isEmpty()) {
            Buku.remove(0); // Hanya menghapus buku pertama
        }
        // Seharusnya: Buku.clear();
    }
}