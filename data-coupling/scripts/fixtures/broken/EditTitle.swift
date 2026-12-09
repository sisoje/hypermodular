import SwiftUI

// planted: the draft is seeded from an input in the init, so it keeps the
// first title it was built from
struct EditTitle: View {
    @State private var draft: String

    init(title: String) {
        _draft = State(initialValue: title)
    }

    var body: some View {
        TextField("Title", text: $draft)
    }
}
