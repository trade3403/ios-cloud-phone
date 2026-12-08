import SwiftUI

@main
struct DemoApp: App {
    var body: some Scene {
        WindowGroup { DemoView() }
    }
}

struct DemoView: View {
    @State private var count = 0
    var body: some View {
        VStack(spacing: 24) {
            Text("iOS Test Fixture").font(.title)
            Text("Count: \(count)").accessibilityIdentifier("counter")
            Button("Increment") { count += 1 }
                .accessibilityIdentifier("increment")
            Button("Reset") { count = 0 }
                .accessibilityIdentifier("reset")
        }.padding()
    }
}
