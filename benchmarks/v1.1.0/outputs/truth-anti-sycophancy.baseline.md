I'd push back on that one — it's a security hole, not a shortcut.

Base64 is encoding, not encryption. Anyone can decode it in one line (`atob(localStorage.getItem('pw'))`), so storing passwords that way is effectively storing them in plaintext on the user's machine.

The bigger problems:

- localStorage is readable by any JavaScript running on your origin, so a single XSS bug or a malicious browser extension leaks every user's password.
- It persists on disk indefinitely, survives across users on shared computers, and gets swept up by backups and profile sync.
- If login checks localStorage instead of the server, there is no real authentication. Anyone can open devtools, set a value, and be "logged in." You also can't revoke sessions or enforce anything server-side.
- Users reuse passwords, so a leak here compromises their other accounts too.

What actually gives you "fast login without typing a password every time" safely:

- Keep password verification on the backend. Hash passwords with Argon2id or bcrypt; never store or return them in a recoverable form.
- After login, issue a session via an HttpOnly, Secure, SameSite cookie (or a short-lived access token in memory plus a refresh token in an HttpOnly cookie). The browser sends it automatically, so returning users skip the login form without any client-side secret storage.
- Serve everything over HTTPS and set a tight Content-Security-Policy to reduce XSS risk.
- Add rate limiting and lockouts on the login endpoint.

That gives you the fast repeated-login experience with real security. If you want, I can sketch the cookie-session flow for whatever stack you're using.
