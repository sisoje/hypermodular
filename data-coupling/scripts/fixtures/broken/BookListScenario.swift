import SwiftUI
import SwiftData

// planted: a query written in a scenario's view, and the delete the
// list calls left unset. Only the detail's scenario sets it.
struct BookListScenario: View {
    var body: some View {
        let byTitle = LazyQuery.query { Query(sort: \Book.title) }
        QueryView(byTitle()) { _ in
            BookList()
        }
        .modelContainer(for: Book.self, inMemory: true)
    }
}
