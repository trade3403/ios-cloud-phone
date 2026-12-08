# ios-cloud-phone

GitHub Actions macOS runner runs an iPhone simulator for the project's own test application. The authenticated Linux dashboard is the intended viewing interface.

## Remaining milestones

- V0.5: actual changing simulator test-app screen embedded in the browser, not a desktop portal, static screenshot, or simulated animation.
- V0.6: authorized interaction with the test application through the browser.
- V0.7: session start/stop, reconnect, and data management.

Local Appium compatibility and bounded screenshot assertions passed in run 47996460767. Browser live-screen integration is not implemented or accepted yet. The existing image preview is not evidence of a live connection. No new remote capture or control agent is included in this change.

Offline regression: `python -m unittest -v test_server`.
