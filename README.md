<h1 align="center">🔐 Secure Password Manager (Python)</h1>

<p align="center">
  An educational password manager built in Python to demonstrate core
  cybersecurity concepts such as encryption, key derivation, and secure
  password storage on Kali Linux.
</p>

<hr>

<h2>📌 Project Overview</h2>

<p>
This project was developed as part of a cybersecurity internship to demonstrate
how Python and Linux can be used together to create secure solutions.
The password manager allows users to securely store and retrieve passwords
using strong cryptographic techniques.
</p>

<p>
All sensitive data is encrypted, and no passwords are ever stored in plain text.
</p>

<hr>

<h2>🛡️ Security Concepts Demonstrated</h2>

<ul>
  <li>Symmetric Encryption (AES via Fernet)</li>
  <li>Password-Based Key Derivation (PBKDF2 + SHA-256)</li>
  <li>Salting to prevent rainbow table attacks</li>
  <li>Secure password input using <code>getpass</code></li>
  <li>Threat-aware and defensive programming</li>
  <li>Secure file handling on Linux</li>
</ul>

<hr>

<h2>⚙️ Technologies Used</h2>

<ul>
  <li>Python 3</li>
  <li>Kali Linux</li>
  <li>cryptography library</li>
  <li>Git & GitHub</li>
</ul>

<hr>

<h2>🚀 How to Run the Program (Kali Linux)</h2>

<ol>
  <li>Clone the repository</li>
</ol>

<pre>
git clone https://github.com/Handsomebranden/password-manager.git
cd password-manager
</pre>

<ol start="2">
  <li>Install required dependency</li>
</ol>

<pre>
pip3 install cryptography
</pre>

<ol start="3">
  <li>Run the program</li>
</ol>

<pre>
python3 password_manager.py
</pre>

<hr>

<h2>🧪 Program Features</h2>

<ul>
  <li>Create a master password on first run</li>
  <li>Derive a secure encryption key from the master password</li>
  <li>Encrypt passwords before saving them to disk</li>
  <li>Decrypt passwords only when requested</li>
  <li>Store passwords securely in encrypted form</li>
</ul>

<hr>

<h2>📸 Screenshots</h2>

<p><strong>Running the Password Manager</strong></p>
<img src="screenshots/run.png" alt="Running the password manager" width="600">

<p><strong>Adding a New Password</strong></p>
<img src="screenshots/add_password.png" alt="Adding a password" width="600">

<p><strong>Retrieving a Stored Password</strong></p>
<img src="screenshots/retrieve_password.png" alt="Retrieving a password" width="600">

<hr>

<h2>⚠️ Security Notice</h2>

<p>
This project is intended for <strong>educational purposes only</strong>.
While it demonstrates real-world security concepts, it is not meant to replace
production-grade password managers.
</p>

<hr>

<h2>👨‍💻 Author</h2>

<p>
<strong>Katlego Motsoaledi</strong><br>
Cybersecurity Intern<br>
Python & Linux Security Enthusiast
</p>

<hr>

<h2>📜 License</h2>

<p>
This project is licensed for educational use.
</p>
