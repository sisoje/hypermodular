import SwiftUI

struct ReadingListScreen: View {
    @Environment(\.storeFailure) private var storeFailure
    @State private var isAdding = false

    var body: some View {
        if let storeFailure {
            // The store did not open. The failure is shown in place of the app.
            ContentUnavailableView("The books could not be opened", systemImage: "externaldrive.badge.xmark", description: Text(storeFailure.localizedDescription))
        } else {
            VStack {
                if isAdding { AddBookField() }
                BookList()
                Button("Add") { isAdding = true }
            }
        }
    }
}
