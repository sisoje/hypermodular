import SwiftUI

// planted: no scenario reaches this view, so the delete it calls is in no
// log. The detail's scenario sets the store's delete, for the detail.
struct RemoveButton: View {
    @Environment(\.bookStore) private var bookStore: BookStore
    let book: Book

    var body: some View {
        Button("Remove") { bookStore.delete(book) }
    }
}
