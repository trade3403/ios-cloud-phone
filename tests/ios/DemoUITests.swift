import XCTest

final class DemoUITests: XCTestCase {
    override func setUpWithError() throws {
        continueAfterFailure = false
    }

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

    func testTextInput() {
        let app = XCUIApplication()
        app.launch()
        let field = app.textFields["fixtureInput"]
        XCTAssertTrue(field.waitForExistence(timeout: 10))
        field.tap()
        field.typeText("Fixture123")
        XCTAssertEqual(field.value as? String, "Fixture123")
        XCTAssertEqual(app.staticTexts["inputEcho"].label, "Entered: Fixture123")
    }

    func testNavigation() {
        let app = XCUIApplication()
        app.launch()
        let button = app.buttons["openDetails"]
        XCTAssertTrue(button.waitForExistence(timeout: 10))
        button.tap()
        XCTAssertTrue(app.staticTexts["detailsTitle"].waitForExistence(timeout: 10))
        app.buttons["returnToFixture"].tap()
        XCTAssertTrue(app.staticTexts["counter"].waitForExistence(timeout: 10))
    }

    func testScroll() {
        let app = XCUIApplication()
        app.launch()
        let scroll = app.scrollViews["fixtureScroll"]
        XCTAssertTrue(scroll.waitForExistence(timeout: 10))
        let end = app.staticTexts["fixtureEnd"]
        for _ in 0..<15 {
            if end.isHittable { break }
            scroll.swipeUp()
        }
        XCTAssertTrue(end.isHittable)
    }
}
