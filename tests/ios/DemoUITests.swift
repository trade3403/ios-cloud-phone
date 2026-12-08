import XCTest

final class DemoUITests: XCTestCase {
    func testCounter() {
        let app = XCUIApplication()
        app.launch()
        XCTAssertTrue(app.staticTexts["counter"].waitForExistence(timeout: 10))
        XCTAssertEqual(app.staticTexts["counter"].label, "Count: 0")
        app.buttons["increment"].tap()
        XCTAssertEqual(app.staticTexts["counter"].label, "Count: 1")
        let attachment = XCTAttachment(screenshot: app.screenshot())
        attachment.name = "Counter test fixture"
        attachment.lifetime = .keepAlways
        add(attachment)
        app.buttons["reset"].tap()
        XCTAssertEqual(app.staticTexts["counter"].label, "Count: 0")
    }
}
