import java.util.List;
import org.example.Book;
import org.example.BookManager;
import org.junit.jupiter.api.Assertions;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

public class BookManagerTest {
    private BookManager bookManager;

    @BeforeEach
    void setup() {
        this.bookManager = new BookManager();
    }

    @Test
    @DisplayName("Test menambahkan buku")
    void testAddBook() {
        Book buku = new Book("Pemrograman", "Andi", 2020);
        this.bookManager.addBook(buku);
        Assertions.assertEquals(1, this.bookManager.getBookCount());
    }

    @Test
    @DisplayName("Test menghapus buku yang ada")
    void testRemoveExistingBook() {
        Book buku = new Book("Basis Data", "Erlangga", 2021);
        this.bookManager.addBook(buku);
        boolean removed = this.bookManager.removeBook("Basis Data");
        Assertions.assertTrue(removed);
        Assertions.assertEquals(0, this.bookManager.getBookCount());
    }

    @Test
    @DisplayName("Test menghapus buku yang tidak ada")
    void testRemoveNonExistingBook() {
        Book buku = new Book("Algoritma", "Budi", 2022);
        this.bookManager.addBook(buku);
        boolean removed = this.bookManager.removeBook("Struktur Data");
        Assertions.assertFalse(removed);
        Assertions.assertEquals(1, this.bookManager.getBookCount());
    }

    @Test
    @DisplayName("Test mencari buku berdasarkan author")
    void testFindBooksByAuthor() {
        Book buku1 = new Book("Pemrograman Java", "Andi", 2020);
        Book buku2 = new Book("Basis Data", "Andi", 2021);
        Book buku3 = new Book("Jaringan Komputer", "Budi", 2022);
        this.bookManager.addBook(buku1);
        this.bookManager.addBook(buku2);
        this.bookManager.addBook(buku3);
        List<Book> booksByAndi = this.bookManager.findBooksByAuthor("Andi");
        Assertions.assertEquals(2, booksByAndi.size());
        Assertions.assertTrue(booksByAndi.stream().allMatch((book) -> book.getPenulis().equals("Andi")));
        List<Book> booksByBudi = this.bookManager.findBooksByAuthor("Budi");
        Assertions.assertEquals(1, booksByBudi.size());
        Assertions.assertEquals("Jaringan Komputer", ((Book)booksByBudi.get(0)).getJudul_Buku());
    }

    @Test
    @DisplayName("Test mendapatkan semua buku")
    void testGetAllBooks() {
        Book buku1 = new Book("Pemrograman", "Andi", 2020);
        Book buku2 = new Book("Basis Data", "Erlangga", 2021);
        this.bookManager.addBook(buku1);
        this.bookManager.addBook(buku2);
        List<Book> allBooks = this.bookManager.getAllBooks();
        Assertions.assertEquals(2, allBooks.size());
        Assertions.assertTrue(allBooks.contains(buku1));
        Assertions.assertTrue(allBooks.contains(buku2));
    }

    @Test
    @DisplayName("Test mencari buku berdasarkan tahun")
    void testFindBooksByYear() {
        Book buku1 = new Book("Pemrograman", "Andi", 2020);
        Book buku2 = new Book("Basis Data", "Erlangga", 2020);
        Book buku3 = new Book("Jaringan", "Budi", 2021);
        this.bookManager.addBook(buku1);
        this.bookManager.addBook(buku2);
        this.bookManager.addBook(buku3);
        List<Book> books2020 = this.bookManager.findBooksByYear(2020);
        Assertions.assertEquals(2, books2020.size());
        Assertions.assertTrue(books2020.stream().allMatch((book) -> book.getTahun() == 2020));
    }

    @Test
    @DisplayName("Test memeriksa apakah buku ada dalam list")
    void testContainsBook() {
        Book buku = new Book("Pemrograman", "Andi", 2020);
        this.bookManager.addBook(buku);
        Assertions.assertTrue(this.bookManager.containsBook("Pemrograman"));
        Assertions.assertFalse(this.bookManager.containsBook("Basis Data"));
    }

    @Test
    @DisplayName("Test menghapus semua buku")
    void testClearAllBooks() {
        Book buku1 = new Book("Pemrograman", "Andi", 2020);
        Book buku2 = new Book("Basis Data", "Erlangga", 2021);
        this.bookManager.addBook(buku1);
        this.bookManager.addBook(buku2);
        Assertions.assertEquals(2, this.bookManager.getBookCount());
        this.bookManager.clearAllBooks();
        Assertions.assertEquals(0, this.bookManager.getBookCount());
    }
}