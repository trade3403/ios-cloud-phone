# ios-cloud-phone

GitHub Actions macOS runner runs an iPhone simulator for the project's own test application. The authenticated Linux dashboard is the intended viewing interface.

## Remaining milestones

- V0.5: actual changing simulator test-app screen embedded in the browser, not a desktop portal, static screenshot, or simulated animation.
- V0.6: authorized interaction with the test application through the browser.
- V0.7: session start/stop, reconnect, and data management.

Local Appium compatibility and bounded screenshot assertions passed in run 47996460767. Browser live-screen integration is not implemented or accepted yet. The existing image preview is not evidence of a live connection. No new remote capture or control agent is included in this change.

## Optional managed simulator preview (Appetize)

The dashboard supports the provider's documented iframe embedding interface:
https://docs.appetize.io/platform/embedding-apps

Use an authorized Appetize account and a simulator build of the project's test app approved for upload to this service. The GitHub Runner remains the build and automated-test environment; the interactive browser preview runs on Appetize, not on that Runner.

An administrator can set `APPETIZE_BUILD_ID` to the build ID from the provider's official embed link and restart the backend. Do not put API keys or passwords in the build ID, URL, or repository. The provider must enforce its own appropriate access restrictions; the dashboard's login alone cannot protect a separately shareable provider URL. Only use non-sensitive test data and an approved build. Confirm plan entitlement, session limits, and any charges before enabling. No account is provisioned, no app is uploaded, and no service is purchased by this change.

Without a valid ID, the existing dashboard remains unchanged. The embedded viewer is not a verified live session until the authorized app starts successfully in the actual browser.

Offline regression: `python -m unittest -v test_server`.
