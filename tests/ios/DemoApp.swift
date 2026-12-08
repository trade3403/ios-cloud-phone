import SwiftUI

@main
struct DemoApp: App {
    var body: some Scene {
        WindowGroup { DemoView() }
    }
}

struct DemoView: View {
    @State private var count = 0
    @State private var input = ""
    @State private var showDetails = false
    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 24) {
                    Text("iOS Test Fixture").font(.title)
                    Text("Count: \(count)").accessibilityIdentifier("counter")
                    Button("Increment") { count += 1 }
                        .accessibilityIdentifier("increment")
                    Button("Reset") { count = 0 }
                        .accessibilityIdentifier("reset")
                    TextField("Test input", text: $input)
                        .textFieldStyle(.roundedBorder)
                        .accessibilityIdentifier("fixtureInput")
                    Text("Entered: \(input)")
                        .accessibilityIdentifier("inputEcho")
                    Button("Open details") { showDetails = true }
                        .accessibilityIdentifier("openDetails")
                    ForEach(1...30, id: \.self) { index in
                        Text("Fixture row \(index)")
                            .frame(maxWidth: .infinity, minHeight: 44)
                            .accessibilityIdentifier("fixtureRow\(index)")
                    }
                    Text("End of fixture").accessibilityIdentifier("fixtureEnd")
                }.padding()
            }
            .accessibilityIdentifier("fixtureScroll")
            .navigationTitle("Fixture")
            .navigationDestination(isPresented: $showDetails) {
                VStack {
                    Text("Fixture details").accessibilityIdentifier("detailsTitle")
                    Button("Return") { showDetails = false }
                        .accessibilityIdentifier("returnToFixture")
                }
            }
        }
    }
}
