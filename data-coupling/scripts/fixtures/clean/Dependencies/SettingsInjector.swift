import SwiftUI

// The settings dependency. Its injector holds the app's @AppStorage keys
// and sets them as bindings, so no feature names a key.
struct SettingsInjector: ViewModifier {
    @AppStorage("sortDescending") private var sortDescending = false
    @AppStorage("toggleCount") private var toggleCount = 0

    func body(content: Content) -> some View {
        content.environment(\.settings, Settings(sortDescending: $sortDescending, toggleCount: $toggleCount))
    }
}
