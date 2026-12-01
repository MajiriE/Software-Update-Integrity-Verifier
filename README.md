# Software Update Integrity Verifier

A Python-based cybersecurity project demonstrating how digital signatures can protect software updates against unauthorized modification and distribution. The verifier uses a trusted publisher's public key to authenticate updates and reject files that fail signature verification.

## Overview

Software updates are an important part of maintaining secure systems, but executing an unverified update can introduce malicious code. This project illustrates how public-key cryptography can establish trust in software updates before they are executed.

The project focuses on two core security properties:

- **Integrity:** Detect whether an update has been modified after signing.
- **Authenticity:** Verify that an update was signed using the private key corresponding to a trusted publisher's public key.

## Key Features

- Digital signature-based software update verification.
- Authentication using a trusted publisher public key.
- Detection and rejection of tampered updates.
- Demonstration of the security risks associated with executing unverified software.
- Python-based educational implementation of secure software distribution concepts.

## How It Works

The following diagram illustrates the project's intended trust model:

```mermaid
graph TD
    A[Publisher creates software update] --> B[Sign with private key]
    B --> C[Distribute update and signature]
    C --> D[Verify with public key]
    D --> E{Is signature valid?}
    E -->|Yes| F[Accept update]
    E -->|No| G[Reject update]
```

1. The publisher prepares an update and signs it using a private key.
2. The update and its digital signature are made available to the recipient.
3. The verifier checks the signature against the update using a trusted public key.
4. A valid signature allows the update to pass verification; an invalid signature causes it to be rejected.

The private key should remain under the publisher's control. The public key must be obtained through a trusted channel.

## Repository Structure

```text
Software-Update-Integrity-Verifier/
├── Demo/         # Demonstration files
├── Publisher/    # Key generation and release signing
├── Tests/        # Signature verification test files
├── Updater/      # Secure and vulnerable updaters
├── .gitignore    # Git ignore rules
└── README.md     # Project documentation
```

## Getting Started

### Prerequisites

- Python 3
- Git
- Python cryptography library

### Installation

Clone the repository:

```bash
git clone https://github.com/MajiriE/Software-Update-Integrity-Verifier.git
cd Software-Update-Integrity-Verifier
```

Install the required Python library:

```bash
python3 -m pip install cryptography
```

Generate the publisher's keys:

```bash
python3 Publisher/sign_release.py keygen
```

This creates the private and public keys in the `Keys/` folder. The private key is kept out of GitHub.

The keys are generated using our assigned group seed for demonstration purposes. In a real system, the private key must be generated securely using unpredictable randomness.

### Signing an Update

To sign the legitimate update, run:

```bash
python3 Publisher/sign_release.py sign Tests/legitimate_update.py
```

This creates a `.sig` file containing the digital signature for the update.


### Running the Secure Updater

Test the legitimate update:

```bash
python3 Updater/secure_updater.py Tests/legitimate_update.py
```

The signature is verified and the update is executed.

Test the tampered update:

```bash
python3 Updater/secure_updater.py Tests/tampered_update.py
```

The update is rejected because the signature is invalid.

Test the unsigned update:

```bash
python3 Updater/secure_updater.py Tests/unsigned_update.py
```

The update is rejected because the signature is missing.

### Group 12 Personalized Release

Our group seed is 12 % 10 = 2.

Sign the personalized update:

```bash
python3 Publisher/sign_release.py sign Tests/group12_update.py
```

Test the personalized update:

```bash
python3 Updater/secure_updater.py Tests/group12_update.py
```

Expected output:

```text
Signature verified successfully.
Executing verified update...
Legitimate Update Executed - Group 12 - Seed 2
```


### Running the Vulnerable Updater

Start a local server in the terminal:

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory Tests
```

Open a second terminal and test the legitimate update:

```bash
python3 Updater/vulnerable_updater.py http://127.0.0.1:8000/legitimate_update.py
```

Test the tampered update:

```bash
python3 Updater/vulnerable_updater.py http://127.0.0.1:8000/tampered_update.py
```

Both updates are accepted and executed because signature verification is skipped. For safety, execution is limited to the two approved demo scripts.

Stop the server by pressing Ctrl+C in the first terminal.

### Testing the Secure Updater Over HTTP

With the local server still running, test the legitimate update:

```bash
python3 Updater/secure_updater.py http://127.0.0.1:8000/legitimate_update.py
```

The signature is verified and the update is executed.

Test the tampered update:

```bash
python3 Updater/secure_updater.py http://127.0.0.1:8000/tampered_update.py
```

The update is rejected because the signature is invalid.

For demonstration safety, execution is currently limited to approved demo scripts.


## Verification Scenarios

The following scenarios describe the expected behavior of a secure signature verification workflow. They can be used as a manual test checklist.

| Scenario | Expected result |
| --- | --- |
| Original update with a valid publisher signature | Accepted |
| Update modified after signing | Rejected |
| Invalid or altered signature | Rejected |
| Signature generated with an untrusted key | Rejected |
| Missing signature | Rejected |

Only execute test updates in a controlled environment. Do not run an unverified update on a trusted system.

## Cybersecurity Concepts Demonstrated

- Public-key cryptography
- Digital signatures
- Data integrity and publisher authentication
- Trust establishment and key management
- Software supply chain security
- Secure update distribution
- Fail-closed verification

## Security Considerations

Digital signatures provide integrity and authenticity when the trusted public key is legitimate and the signing private key remains secure. A valid signature does not, by itself, guarantee that software is free from vulnerabilities or malicious behavior.

For a production update system, additional safeguards should include secure key storage, key rotation and revocation, rollback protection, authenticated distribution, and verification of the exact bytes that will be executed.

This project is intended as an educational demonstration rather than a complete production-grade software update framework.
