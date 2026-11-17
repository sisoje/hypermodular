import SwiftUI
import SwiftData

// A scenario that asks the query service itself. Nothing is reported.
struct BookListScenario: View {
    @Environment(\.bookQueries) private var bookQueries: BookQueries

    var body: some View {
        QueryView(bookQueries.sorted(false)) { $books in
            Text("\(books.count)")
        }
        .modelContainer(for: Book.self, inMemory: true)
    }
}
