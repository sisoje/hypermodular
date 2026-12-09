import SwiftUI

@main
struct ReadingListApp: App {
    var body: some Scene {
        WindowGroup {
            ReadingListScreen()
                .modifier(BookStoreInjector())
                .modifier(SettingsInjector())
                .collectFlow(\.deeplink)
        }
    }
}
