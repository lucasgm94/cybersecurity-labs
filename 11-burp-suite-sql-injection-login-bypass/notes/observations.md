# Lab Observations & Operational Notes

## Intercept & Proxy Workflow

- **Intercept Toggle Behavior:** When **Intercept** is turned on in `Proxy > Intercept`, Burp holds matching requests (such as `GET http://localhost:3000/`) until **Forward** is clicked or **Intercept** is turned off. Turning Intercept off while browsing makes it easier to let assets load normally and review traffic in `Proxy > HTTP history`.
- **Finding `POST /rest/user/login` in HTTP History:** Sorting or scanning `Proxy > HTTP history` by time/method helps locate `POST /rest/user/login` (`127.0.0.1` on listener port `8080`) after submitting the login form. Ensuring no restrictive display filter hides `POST` requests avoids missing the login call.

## Payload & Repeater Notes

- **Trailing Space in `-- `:** Using `' or 1=1-- ` with a space after `--` ensures the comment token is cleanly recognized in SQL dialects (such as SQLite) that require whitespace or a newline after `--`.
- **JSON Integrity in Repeater:** When editing `"email"` inside the JSON payload in Repeater (`{"email":"' or 1=1-- ","password":"123456"}`), keep surrounding double quotes and commas intact so the request body remains valid JSON (`Content-Type: application/json`).
- **Response Comparison (`401` vs `200`):** Comparing status code (`401 Unauthorized` vs `200 OK`), response length, and body content (`Invalid email or password.` vs JSON containing `authentication.token`) provides clear proof of state change during exploitation.

## Browser & Session Observations

- **UI Login vs. Repeater:** Submitting the payload through the browser UI triggers the frontend login request and sets up the client session state, bringing the browser to `http://localhost:3000/#/search` and prompting the browser password manager.
- **Follow-Up Requests:** In `Proxy > HTTP history`, the `200` login response is followed by requests such as `/rest/user/whoami` and `/rest/basket/1`, confirming the session is active within the application.

## Docker & Burp Cleanup Notes

- **Temporary Project in Memory:** Burp Suite Community Edition ran with a temporary project in memory (`v2026.2.4`); closing Burp discards in-memory project state, so screenshots and Markdown files must be saved to disk beforehand.
- **Docker Socket Permissions & Container Stop:** Running `docker ps` without `sudo` (or without the user in the `docker` group) returned a permission error on `/var/run/docker.sock`. Using `sudo docker ps` listed container `a447e071fe11` (`juice-shop`, `127.0.0.1:3000->3000/tcp`), which can be stopped after testing with `sudo docker stop juice-shop`.