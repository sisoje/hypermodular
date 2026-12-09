import SwiftUI

// not planted: the detail's own scenario sets the delete it calls
// planted: the scenario sets the insert of another contract, the shelf,
// and not the store's insert the detail calls
struct BookDetail: View {
    @Environment(\.bookStore) private var bookStore: BookStore
    let book: Book

    var body: some View {
        VStack {
            Text(book.title)
            Button("Delete") { bookStore.delete(book) }
            Button("Duplicate") { bookStore.insert(book) }
            DetailFooter(book: book)
        }
    }
}
