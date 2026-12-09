import SwiftUI

// not planted: the detail constructs this view, so the detail's scenario
// reaches it, and that scenario sets the delete it calls
struct DetailFooter: View {
    @Environment(\.bookStore) private var bookStore: BookStore
    let book: Book

    var body: some View {
        Button("Delete this book") { bookStore.delete(book) }
    }
}
