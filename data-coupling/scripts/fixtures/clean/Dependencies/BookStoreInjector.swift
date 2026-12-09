import SwiftData
import SwiftUI

// The store dependency. Its injector opens the store and keeps the outcome.
// A store that did not open sets storeFailure and nothing else.
struct BookStoreInjector: ViewModifier {
    @State private var opened: Result<ModelContainer, any Error> = Result { try ModelContainer(for: Book.self) }

    func body(content: Content) -> some View {
        switch opened {
        case .success(let container):
            content
                .modifier(BookStoreWrites())
                .environment(\.bookQueries, BookQueries(sorted: { descending in Query(sorted(descending: descending)) }))
                .modelContainer(container)
        case .failure(let error):
            content.environment(\.storeFailure, error)
        }
    }
}

// Reads the context from the environment, so it sits inside .modelContainer.
struct BookStoreWrites: ViewModifier {
    @Environment(\.modelContext) private var context

    func body(content: Content) -> some View {
        content.environment(\.bookStore, BookWrites(context: context).bookStore)
    }
}

// The live value, a struct over the context with each capability as a method.
struct BookWrites {
    let context: ModelContext

    func insert(_ book: Book) { context.insert(book) }
    func delete(_ book: Book) { context.delete(book) }

    var bookStore: BookStore { BookStore(insert: insert, delete: delete) }
}

// The store's knowledge of one query: its argument in, the fetch out.
func sorted(descending: Bool) -> FetchDescriptor<Book> {
    FetchDescriptor(sortBy: [SortDescriptor(\.title, order: descending ? .reverse : .forward)])
}
