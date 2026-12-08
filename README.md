# ios-cloud-phone

## V0.5 authorized live desktop integration

The authenticated dashboard supports an optional administrator-configured HTTPS desktop provider portal using the environment variable `REMOTE_VIEW_URL`. Use a separately provisioned, authenticated remote desktop service on a Mac you own or administer. The provider must enforce its own access controls and device consent. Configure a stable login/launch URL without credentials, query tokens or fragments. The dashboard never forwards PHONE_TOKEN to that provider.

If no provider URL is configured, the dashboard explicitly shows that the live desktop is not configured. The legacy image preview is labeled separately; it does not indicate a live desktop connection. This integration does not install or start remote access agents, relay desktop traffic, or modify hosted CI runner access. A real authenticated live session on the authorized Mac is still required for V0.5 acceptance.

Run offline regression tests: `python -m unittest -v test_server`.
