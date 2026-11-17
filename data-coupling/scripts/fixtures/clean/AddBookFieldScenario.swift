import SwiftUI

// A scenario of the field. The store's insert logs.
struct AddBookFieldScenario: View {
    @TestAction private var insert: (Book) -> Void = { _ in }

    var body: some View {
        AddBookField()
            .environment(\.bookStore, BookStore(insert: insert))
    }
}
