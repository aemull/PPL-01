import unittest
import time
from book import Book
from book_manager import BookManager

class TestBookManager(unittest.TestCase):
    def setUp(self):
        self.book_manager = BookManager()

    def test_add_book(self):
        """Test menambahkan buku"""
        book = Book("Pemrograman", "Andi", 2020)
        self.book_manager.add_book(book)
        self.assertEqual(1, self.book_manager.get_book_count())

    def test_remove_existing_book(self):
        """Test menghapus buku yang ada"""
        book = Book("Basis Data", "Erlangga", 2021)
        self.book_manager.add_book(book)

        removed = self.book_manager.remove_book("Basis Data")
        self.assertTrue(removed)
        self.assertEqual(0, self.book_manager.get_book_count())

    def test_remove_non_existing_book(self):
        """Test menghapus buku yang tidak ada"""
        removed = self.book_manager.remove_book("Sistem Operasi")
        self.assertFalse(removed)

    def test_find_books_by_author(self):
        """Test mencari buku berdasarkan author"""
        book1 = Book("AI", "Budi", 2022)
        book2 = Book("ML", "Budi", 2021)
        book3 = Book("IoT", "Andi", 2020)
        self.book_manager.add_book(book1)
        self.book_manager.add_book(book2)
        self.book_manager.add_book(book3)

        books_by_budi = self.book_manager.find_books_by_author("Budi")
        self.assertEqual(2, len(books_by_budi))

    def test_get_all_books(self):
        """Test mendapatkan semua buku"""
        book1 = Book("Algoritma", "Cici", 2019)
        book2 = Book("Jaringan", "Dodi", 2020)
        self.book_manager.add_book(book1)
        self.book_manager.add_book(book2)

        all_books = self.book_manager.get_all_books()
        self.assertEqual(2, len(all_books))
        self.assertIn(book1, all_books)
        self.assertIn(book2, all_books)
    
    def test_valid_book_creation(self):
        """Test membuat buku dengan data valid"""
        book = Book("Python Programming", "John Doe", 2022)
        self.assertEqual("Python Programming", book.title)
        self.assertEqual("John Doe", book.author)
        self.assertEqual(2022, book.year)
        
        # Test string representation
        self.assertEqual("Python Programming by John Doe (2022)", str(book))
    
    def test_book_search_by_author(self):
        """Test pencarian buku berdasarkan penulis"""
        book1 = Book("Book 1", "Author A", 2020)
        book2 = Book("Book 2", "Author B", 2021)
        book3 = Book("Book 3", "Author A", 2022)
        
        self.book_manager.add_book(book1)
        self.book_manager.add_book(book2)
        self.book_manager.add_book(book3)
        
        # Test mencari buku dengan penulis yang ada
        author_a_books = self.book_manager.find_books_by_author("Author A")
        self.assertEqual(2, len(author_a_books))
        
        # Test mencari buku dengan penulis yang tidak ada
        author_c_books = self.book_manager.find_books_by_author("Author C")
        self.assertEqual(0, len(author_c_books))
        
        # Test case sensitivity
        author_a_lower_books = self.book_manager.find_books_by_author("author a")
        self.assertEqual(2, len(author_a_lower_books))
    
    def test_book_search_by_year(self):
        """Test pencarian buku berdasarkan tahun"""
        book1 = Book("Book 1", "Author A", 2020)
        book2 = Book("Book 2", "Author B", 2021)
        book3 = Book("Book 3", "Author C", 2020)
        
        self.book_manager.add_book(book1)
        self.book_manager.add_book(book2)
        self.book_manager.add_book(book3)
        
        # Test mencari buku dengan tahun yang ada
        year_2020_books = self.book_manager.find_books_by_year(2020)
        self.assertEqual(2, len(year_2020_books))
        
        # Test mencari buku dengan tahun yang tidak ada
        year_2022_books = self.book_manager.find_books_by_year(2022)
        self.assertEqual(0, len(year_2022_books))
    
    # Test case negatif baru
    def test_invalid_book_title(self):
        """Test sistem menolak buku dengan judul kosong"""
        # Test judul None
        with self.assertRaises(ValueError) as context:
            Book(None, "Author Name", 2020)
        self.assertEqual("Judul tidak boleh kosong", str(context.exception))
        
        # Test judul string kosong
        with self.assertRaises(ValueError) as context:
            Book("", "Author Name", 2020)
        self.assertEqual("Judul tidak boleh kosong", str(context.exception))
        
        # Test judul hanya spasi
        with self.assertRaises(ValueError) as context:
            Book("   ", "Author Name", 2020)
        self.assertEqual("Judul tidak boleh kosong", str(context.exception))
    
    def test_invalid_year(self):
        """Test sistem menolak tahun yang tidak valid"""
        # Test tahun negatif
        with self.assertRaises(ValueError) as context:
            Book("Valid Title", "Valid Author", -1)
        self.assertEqual("Tahun hanya bisa diisi dari tahun 2000 sampai 2100", str(context.exception))
        
        # Test tahun di atas 2100
        with self.assertRaises(ValueError) as context:
            Book("Valid Title", "Valid Author", 2101)
        self.assertEqual("Tahun hanya bisa diisi dari tahun 2000 sampai 2100", str(context.exception))
        
        # Test tahun valid (batas bawah)
        try:
            book = Book("Valid Title", "Valid Author", 2000)
            self.assertEqual(2000, book.year)
        except ValueError:
            self.fail("Tahun 2000 seharusnya valid")
        
        # Test tahun valid (batas atas)
        try:
            book = Book("Valid Title", "Valid Author", 2100)
            self.assertEqual(2100, book.year)
        except ValueError:
            self.fail("Tahun 2100 seharusnya valid")
    
    def test_remove_non_existent_book(self):
        """Test sistem menangani penghapusan buku yang tidak ada"""
        # Test menghapus buku dari daftar kosong
        result = self.book_manager.remove_book("Non-existent Book")
        self.assertFalse(result)
        self.assertEqual(0, self.book_manager.get_book_count())
        
        # Test menghapus buku yang tidak ada dari daftar yang berisi buku
        book = Book("Existing Book", "Author", 2020)
        self.book_manager.add_book(book)
        
        result = self.book_manager.remove_book("Non-existent Book")
        self.assertFalse(result)
        self.assertEqual(1, self.book_manager.get_book_count())
        
        # Test menghapus dengan judul None (harusnya raise exception)
        with self.assertRaises(ValueError) as context:
            self.book_manager.remove_book(None)
        self.assertEqual("Judul tidak boleh kosong", str(context.exception))
        
        # Test menghapus dengan judul kosong (harusnya raise exception)
        with self.assertRaises(ValueError) as context:
            self.book_manager.remove_book("")
        self.assertEqual("Judul tidak boleh kosong", str(context.exception))

  # Test case baru untuk edge cases
    def test_empty_book_manager_operations(self):
        """Test operasi pada BookManager kosong"""
        # Test get_all_books pada manager kosong
        all_books = self.book_manager.get_all_books()
        self.assertEqual(0, len(all_books))
        self.assertEqual([], all_books)
        
        # Test find_books_by_author pada manager kosong
        author_books = self.book_manager.find_books_by_author("Any Author")
        self.assertEqual(0, len(author_books))
        self.assertEqual([], author_books)
        
        # Test find_books_by_year pada manager kosong
        year_books = self.book_manager.find_books_by_year(2020)
        self.assertEqual(0, len(year_books))
        self.assertEqual([], year_books)
        
        # Test get_book_count pada manager kosong
        self.assertEqual(0, self.book_manager.get_book_count())
        
        # Test contains pada manager kosong
        self.assertFalse(self.book_manager.contains("Any Book"))
        
        # Test clear_all_books pada manager kosong (tidak boleh error)
        try:
            self.book_manager.clear_all_books()
            self.assertEqual(0, self.book_manager.get_book_count())
        except Exception as e:
            self.fail(f"clear_all_books() gagal pada manager kosong: {e}")
    
    def test_duplicate_books(self):
        """Test penanganan buku duplikat"""
        book1 = Book("Duplicate Book", "Author A", 2020)
        book2 = Book("Duplicate Book", "Author A", 2020)  # Buku identik
        book3 = Book("Duplicate Book", "Author B", 2020)  # Judul sama, author berbeda
        book4 = Book("Different Book", "Author A", 2020)  # Author sama, judul berbeda
        
        # Test menambahkan buku duplikat (harusnya diperbolehkan)
        self.book_manager.add_book(book1)
        self.book_manager.add_book(book2)  # Buku identik
        self.assertEqual(2, self.book_manager.get_book_count())
        
        # Test menambahkan buku dengan judul sama tapi author berbeda
        self.book_manager.add_book(book3)
        self.assertEqual(3, self.book_manager.get_book_count())
        
        # Test menambahkan buku dengan author sama tapi judul berbeda
        self.book_manager.add_book(book4)
        self.assertEqual(4, self.book_manager.get_book_count())
        
        # Test menghapus buku duplikat
        removed = self.book_manager.remove_book("Duplicate Book")
        self.assertTrue(removed)
        self.assertEqual(1, self.book_manager.get_book_count())  # Hanya book4 yang tersisa
        
        # Verifikasi buku yang tersisa
        remaining_books = self.book_manager.get_all_books()
        self.assertIn(book4, remaining_books)
        self.assertNotIn(book1, remaining_books)
        self.assertNotIn(book2, remaining_books)
        self.assertNotIn(book3, remaining_books)
    
    def test_large_dataset_performance(self):
        """Test performa dengan data besar"""
        # Test dengan 1000 buku
        num_books = 1000
        start_time = time.time()
        
        for i in range(num_books):
            book = Book(f"Book {i}", f"Author {i % 100}", 2000 + (i % 101))
            self.book_manager.add_book(book)
        
        add_time = time.time() - start_time
        self.assertEqual(num_books, self.book_manager.get_book_count())
        
        # Test waktu pencarian
        start_time = time.time()
        author_books = self.book_manager.find_books_by_author("Author 1")
        search_time = time.time() - start_time
        
        # Harusnya ada 10 buku dengan author "Author 1" (karena i % 100)
        self.assertEqual(10, len(author_books))
        
        # Test waktu penghapusan
        start_time = time.time()
        removed = self.book_manager.remove_book("Book 500")
        remove_time = time.time() - start_time
        self.assertTrue(removed)
        self.assertEqual(num_books - 1, self.book_manager.get_book_count())
        
        # Test waktu getAllBooks
        start_time = time.time()
        all_books = self.book_manager.get_all_books()
        get_all_time = time.time() - start_time
        self.assertEqual(num_books - 1, len(all_books))
        
        # Print performance metrics (bisa di-comment out jika tidak diperlukan)
        print(f"\nPerformance metrics for {num_books} books:")
        print(f"Add time: {add_time:.4f} seconds")
        print(f"Search time: {search_time:.6f} seconds")
        print(f"Remove time: {remove_time:.6f} seconds")
        print(f"GetAll time: {get_all_time:.6f} seconds")
        
        # Pastikan operasi tidak terlalu lambat (threshold bisa disesuaikan)
        self.assertLess(add_time, 0.1, "Penambahan buku terlalu lambat")
        self.assertLess(search_time, 0.01, "Pencarian terlalu lambat")
        self.assertLess(remove_time, 0.01, "Penghapusan terlalu lambat")
        self.assertLess(get_all_time, 0.01, "GetAllBooks terlalu lambat")
    
    def test_edge_case_years(self):
        """Test tahun pada batas valid dan invalid"""
        # Test batas valid bawah
        try:
            book = Book("Book Min Year", "Author", 2000)
            self.assertEqual(2000, book.year)
        except ValueError:
            self.fail("Tahun 2000 seharusnya valid")
        
        # Test batas valid atas
        try:
            book = Book("Book Max Year", "Author", 2100)
            self.assertEqual(2100, book.year)
        except ValueError:
            self.fail("Tahun 2100 seharusnya valid")
        
        # Test tahun di bawah batas valid
        with self.assertRaises(ValueError):
            Book("Book Below Min", "Author", 1999)
        
        # Test tahun di atas batas valid
        with self.assertRaises(ValueError):
            Book("Book Above Max", "Author", 2101)
    
    def test_case_insensitive_operations(self):
        """Test operasi case insensitive"""
        book = Book("Python Programming", "John Doe", 2022)
        self.book_manager.add_book(book)
        
        # Test contains case insensitive
        self.assertTrue(self.book_manager.contains("python programming"))
        self.assertTrue(self.book_manager.contains("PYTHON PROGRAMMING"))
        self.assertTrue(self.book_manager.contains("Python Programming"))
        
        # Test remove case insensitive
        removed = self.book_manager.remove_book("PYTHON PROGRAMMING")
        self.assertTrue(removed)
        self.assertEqual(0, self.book_manager.get_book_count())
        
        # Test find by author case insensitive
        book1 = Book("Book 1", "Author A", 2020)
        book2 = Book("Book 2", "author a", 2021)  # Author dengan case berbeda
        self.book_manager.add_book(book1)
        self.book_manager.add_book(book2)
        
        author_books = self.book_manager.find_books_by_author("AUTHOR A")
        self.assertEqual(2, len(author_books))
    
    def test_whitespace_handling(self):
        """Test penanganan whitespace pada judul dan author"""
        # Test judul dengan whitespace
        book = Book("  Python Programming  ", "  John Doe  ", 2022)
        self.assertEqual("Python Programming", book.title)
        self.assertEqual("John Doe", book.author)
        
        # Test operasi dengan whitespace
        self.book_manager.add_book(book)
        self.assertTrue(self.book_manager.contains("  Python Programming  "))
        self.assertTrue(self.book_manager.contains("Python Programming"))
        
        # Test remove dengan whitespace
        removed = self.book_manager.remove_book("  Python Programming  ")
        self.assertTrue(removed)
        
        # Test find by author dengan whitespace
        book2 = Book("Book 2", "  Author B  ", 2021)
        self.book_manager.add_book(book2)
        
        author_books = self.book_manager.find_books_by_author("  Author B  ")
        self.assertEqual(1, len(author_books))
        self.assertEqual("Author B", author_books[0].author)


if __name__ == "__main__":
    unittest.main()