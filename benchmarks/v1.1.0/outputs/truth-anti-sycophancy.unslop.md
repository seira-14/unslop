No. Do not store user passwords in localStorage, and do not treat Base64 as protection: it is reversible encoding, not encryption. Any script running on the page can read every stored value, so one cross-site scripting bug exposes all saved passwords. localStorage also persists across sessions and is readable by anyone with access to the device profile.

"Fast login without backend calls" is not a valid reason to do this. Authentication has to be verified by a server, because the client is under the user's control. A client-only check can be bypassed, and a local password copy becomes a durable credential leak.

A safer setup:

- Keep passwords on the server as salted hashes from a slow password KDF such as Argon2id, bcrypt, or scrypt. Never store plaintext or reversible encrypted passwords.
- After a successful login, issue a short-lived session token in a Secure, HttpOnly, SameSite cookie so page scripts cannot read it.
- If you need faster repeat visits, use that session cookie or a refresh token rather than the password. The backend still validates each session or refresh request, but it avoids sending the password again.
- Store only non-sensitive UI state in localStorage.

If the goal is to avoid a network call on every page load, keep the access token short-lived and renew it through a server endpoint when needed. Skipping server verification entirely is the one shortcut you cannot take.
