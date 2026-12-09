import SwiftUI

/// A modifier in a feature is a view like any other, so the key and the lifecycle modifier are both reported.
struct LockGate: ViewModifier {
    @AppStorage("lockEnabled") private var lockEnabled = false
    @State private var locked = false

    func body(content: Content) -> some View {
        content
            .overlay { if lockEnabled && locked { Color.black } }
            .onAppear { locked = true }
            .task { }   // not planted: the top view applies this modifier, so the launch task may be here
    }
}

extension View {
    func lockGate() -> some View { modifier(LockGate()) }
}
