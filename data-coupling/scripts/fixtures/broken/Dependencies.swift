import SwiftUI

// The data coupling layer of the reading-list fixture. Never compiled;
// read by habits.py.
struct Book {
    var title: String
}

struct BookStore {
    var insert: (Book) -> Void = { _ in }
    var delete: (Book) -> Void = { _ in }
}

// A second contract with a closure of the same name as the store's.
struct Shelf {
    var insert: (Book) -> Void = { _ in }
}

// The store's reads, the query service. A member takes what its query
// depends on and answers the query not built yet.
@LazyQueries
struct BookQueries {
    var sorted: (_ descending: Bool) -> LazyQuery<Book, [Book]>
}

// The app's @AppStorage keys, as bindings. Each is declared @Binding,
// so a feature reads and writes the value by its name.
struct Settings {
    @Binding var sortDescending: Bool
    @Binding var toggleCount: Int

    init(sortDescending: Binding<Bool> = .constant(false), toggleCount: Binding<Int> = .constant(0)) {
        _sortDescending = sortDescending
        _toggleCount = toggleCount
    }
}

extension EnvironmentValues {
    @Entry var bookStore = BookStore()
    @Entry var shelf = Shelf()
    @Entry var bookQueries = BookQueries.defaultQueries
    @Entry var settings = Settings()
    // Why the store did not open. nil while it is open.
    @Entry var storeFailure: (any Error)? = nil
    // A link the system opens the app with, whole.
    @FlowUp var deeplink: (URL) -> Void
}
