import SwiftUI

// not planted: the detail's own scenario sets the delete it calls
struct BookDetail: View {
    @Environment(\.bookStore) private var bookStore: BookStore
    let book: Book

    var body: some View {
        VStack {
            Text(book.title)
            Button("Delete") { bookStore.delete(book) }
        }
    }
}
