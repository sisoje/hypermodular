import SwiftUI

struct BookDetailScenario: View {
    @TestAction private var delete: (Book) -> Void = { _ in }
    @TestAction private var insert: (Book) -> Void = { _ in }

    var body: some View {
        BookDetail(book: Book(title: "Dune"))
            .environment(\.bookStore, BookStore(delete: delete))
            .environment(\.shelf, Shelf(insert: insert))
    }
}
