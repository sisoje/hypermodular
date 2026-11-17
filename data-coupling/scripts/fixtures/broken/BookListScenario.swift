import SwiftUI
import SwiftData

// planted: a query written in a scenario's view
struct BookListScenario: View {
    var body: some View {
        let byTitle = LazyQuery.query { Query(sort: \Book.title) }
        QueryView(byTitle()) { $books in
            Text("\(books.count)")
        }
        .modelContainer(for: Book.self, inMemory: true)
    }
}
