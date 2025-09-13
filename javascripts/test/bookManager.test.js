const Book = require('../book');
const BookManager = require('../bookmManager');

describe('BookManager', () => {
    let bookManager;

    beforeEach(() => {
        bookManager = new BookManager();
    });

    test('Test menambahkan buku', () => {
        const book = new Book("Test Book", "Test Author", 2023);
        bookManager.addBook(book);
        expect(bookManager.getBookCount()).toBe(1);
    });

    test('Test menghapus buku yang ada', () => {
        const book = new Book("To Remove", "Author", 2023);
        bookManager.addBook(book);

        const removed = bookManager.removeBook("To Remove");
        expect(removed).toBe(true);
        expect(bookManager.getBookCount()).toBe(0);
    });

    test('Test menghapus buku yang tidak ada', () => {
        const removed = bookManager.removeBook("Not Exist");
        expect(removed).toBe(false);
    });

    test('Test mencari buku berdasarkan author', () => {
        const book1 = new Book("AI", "Budi", 2021);
        const book2 = new Book("ML", "Budi", 2022);
        const book3 = new Book("IoT", "Andi", 2023);
        bookManager.addBook(book1);
        bookManager.addBook(book2);
        bookManager.addBook(book3);

        const booksByBudi = bookManager.findBooksByAuthor("Budi");
        expect(booksByBudi.length).toBe(2);
        expect(booksByBudi).toEqual(expect.arrayContaining([book1, book2]));
    });

    test('Test mendapatkan semua buku', () => {
        const book1 = new Book("Algoritma", "Cici", 2019);
        const book2 = new Book("Jaringan", "Dodi", 2020);
        bookManager.addBook(book1);
        bookManager.addBook(book2);

        const allBooks = bookManager.getAllBooks();
        expect(allBooks.length).toBe(2);
        expect(allBooks).toEqual(expect.arrayContaining([book1, book2]));
    });
});
