import SwiftUI

struct Furniture: View {
    @UnstructuredTask private var load: Task<Void, Never>?
    // planted: three lifecycle modifiers in a view, a plain task among them
    var body: some View {
        Text("furniture")
            .onAppear { }
            .task(id: 1) { }
            .task { }
    }

    // not planted: a task assigned through an optional's map is held, on one line or two
    func pick(_ item: Int?) {
        load = item.map { item in Task { _ = item } }
        load = item.map { item in
            Task { _ = item }
        }
    }

    // planted: the only `=` on the line is a default argument, so nobody holds this task
    func each(_ items: [Int], limit: Int = 3) { items.map { item in Task { _ = item } } }
}
