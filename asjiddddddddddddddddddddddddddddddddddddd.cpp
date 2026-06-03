#pragma execution_character_set("utf-8")
#define NOMINMAX

#include <algorithm>
#include <cctype>
#include <fstream>
#include <iostream>
#include <limits>
#include <string>
#include <vector>
#include <windows.h>

using namespace std;

const string FILE_NAME = "books.txt";

struct Book {
    string title;
    string author;
    int year;
};

void printLine() {
    cout << "--------------------------------------------------\n";
}

void waitEnter() {
    cout << "\nНажмите Enter, чтобы продолжить...";
    cin.ignore(numeric_limits<streamsize>::max(), '\n');
}

int readNumber(const string& message, int minValue) {
    int number;

    while (true) {
        cout << message;

        if (cin >> number && number >= minValue) {
            cin.ignore(numeric_limits<streamsize>::max(), '\n');
            return number;
        }

        cout << "Ошибка: введите число не меньше " << minValue << ".\n";
        cin.clear();
        cin.ignore(numeric_limits<streamsize>::max(), '\n');
    }
}

string readText(const string& message) {
    string text;

    while (true) {
        cout << message;
        getline(cin, text);

        if (!text.empty()) {
            return text;
        }

        cout << "Поле не должно быть пустым.\n";
    }
}

// Экранирование нужно, чтобы символы '\' и '|' безопасно сохранялись в файл.
string encode(const string& text) {
    string result;

    for (char symbol : text) {
        if (symbol == '\\' || symbol == '|') {
            result += '\\';
        }
        result += symbol;
    }

    return result;
}

string decode(const string& text) {
    string result;
    bool escaped = false;

    for (char symbol : text) {
        if (escaped) {
            result += symbol;
            escaped = false;
        }
        else if (symbol == '\\') {
            escaped = true;
        }
        else {
            result += symbol;
        }
    }

    if (escaped) {
        result += '\\';
    }

    return result;
}

vector<string> splitBookLine(const string& line) {
    vector<string> parts;
    string current;
    bool escaped = false;

    for (char symbol : line) {
        if (escaped) {
            current += '\\';
            current += symbol;
            escaped = false;
        }
        else if (symbol == '\\') {
            escaped = true;
        }
        else if (symbol == '|') {
            parts.push_back(current);
            current.clear();
        }
        else {
            current += symbol;
        }
    }

    if (escaped) {
        current += '\\';
    }

    parts.push_back(current);
    return parts;
}

string toLowerEnglish(string text) {
    transform(text.begin(), text.end(), text.begin(),
        [](unsigned char symbol) { return static_cast<char>(tolower(symbol)); });

    return text;
}

bool containsText(const string& source, const string& query) {
    string sourceLower = toLowerEnglish(source);
    string queryLower = toLowerEnglish(query);

    return sourceLower.find(queryLower) != string::npos;
}

void addBook(vector<Book>& books) {
    printLine();
    cout << "Добавление новой книги\n";
    printLine();

    Book book;
    book.title = readText("Название: ");
    book.author = readText("Автор: ");
    book.year = readNumber("Год издания: ", 1);

    books.push_back(book);
    cout << "\nКнига добавлена.\n";
}

void showBooks(const vector<Book>& books) {
    printLine();
    cout << "Каталог книг\n";
    printLine();

    if (books.empty()) {
        cout << "Каталог пуст.\n";
        return;
    }

    for (size_t i = 0; i < books.size(); ++i) {
        cout << i + 1 << ". " << books[i].title << "\n";
        cout << "   Автор: " << books[i].author << "\n";
        cout << "   Год:   " << books[i].year << "\n";
    }
}

void searchBooks(const vector<Book>& books) {
    printLine();
    cout << "Поиск книги\n";
    printLine();

    if (books.empty()) {
        cout << "Каталог пуст.\n";
        return;
    }

    string query = readText("Введите название или автора: ");
    bool found = false;

    cout << "\nРезультаты поиска:\n";

    for (const Book& book : books) {
        if (containsText(book.title, query) || containsText(book.author, query)) {
            cout << "- " << book.title << " | " << book.author << " | " << book.year << "\n";
            found = true;
        }
    }

    if (!found) {
        cout << "Ничего не найдено.\n";
    }
}

void saveBooks(const vector<Book>& books) {
    ofstream file(FILE_NAME);

    if (!file) {
        cout << "Ошибка: не удалось открыть файл для сохранения.\n";
        return;
    }

    for (const Book& book : books) {
        file << encode(book.title) << '|'
             << encode(book.author) << '|'
             << book.year << '\n';
    }

    cout << "Данные сохранены в файл " << FILE_NAME << ".\n";
}

void loadBooks(vector<Book>& books) {
    ifstream file(FILE_NAME);

    if (!file) {
        cout << "Файл " << FILE_NAME << " пока не найден. Начинаем с пустого каталога.\n";
        return;
    }

    vector<Book> loadedBooks;
    string line;

    while (getline(file, line)) {
        vector<string> parts = splitBookLine(line);

        if (parts.size() != 3) {
            continue;
        }

        try {
            Book book;
            book.title = decode(parts[0]);
            book.author = decode(parts[1]);
            book.year = stoi(parts[2]);
            loadedBooks.push_back(book);
        }
        catch (...) {
            // Некорректные строки пропускаются, чтобы программа не завершалась с ошибкой.
        }
    }

    books = loadedBooks;
    cout << "Загружено книг: " << books.size() << ".\n";
}

void showMenu() {
    printLine();
    cout << "БИБЛИОТЕЧНЫЙ КАТАЛОГ\n";
    printLine();
    cout << "1. Добавить книгу\n";
    cout << "2. Показать все книги\n";
    cout << "3. Найти книгу\n";
    cout << "4. Сохранить в файл\n";
    cout << "5. Загрузить из файла\n";
    cout << "0. Выход\n";
    printLine();
}

int main() {
    SetConsoleCP(CP_UTF8);
    SetConsoleOutputCP(CP_UTF8);

    vector<Book> books;
    loadBooks(books);

    while (true) {
        showMenu();

        int choice = readNumber("Выберите пункт меню: ", 0);
        cout << '\n';

        switch (choice) {
        case 1:
            addBook(books);
            break;
        case 2:
            showBooks(books);
            break;
        case 3:
            searchBooks(books);
            break;
        case 4:
            saveBooks(books);
            break;
        case 5:
            loadBooks(books);
            break;
        case 0:
            saveBooks(books);
            cout << "Работа завершена. До свидания!\n";
            return 0;
        default:
            cout << "Такого пункта меню нет.\n";
            break;
        }

        waitEnter();
        cout << "\n\n";
    }
}
