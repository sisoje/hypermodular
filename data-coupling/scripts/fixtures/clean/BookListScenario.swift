import SwiftUI

// A scenario of the list. The store's delete logs, and the query the
// list asks is set to a fixed result.
struct BookListScenario: View {
    @TestAction private var delete: (Book) -> Void = { _ in }

    var body: some View {
        BookList()
            .environment(\.bookStore, BookStore(delete: delete))
            .environment(\.bookQueries.sorted) { _ in .result([Book(title: "Dune")]) }
    }
}
