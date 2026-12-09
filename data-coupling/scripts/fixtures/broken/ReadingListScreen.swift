import SwiftUI

// not planted: the App constructs this view, so it is the node above the
// stack and the tabs, and the launch task is its to carry
struct ReadingListScreen: View {
    var body: some View {
        VStack {
            AddBookField()
            BookList()
        }
        .task { }
        .lockGate()
    }
}
