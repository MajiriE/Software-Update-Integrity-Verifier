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
├── Publisher/     # Publisher-side project files
├── .gitignore     # Git ignore rules
└── README.md      # Project documentation
```

## Getting Started

### Prerequisites

- Python 3
- Git
- Any additional dependencies required by the project scripts

### Installation

Clone the repository:

```bash
git clone https://github.com/MajiriE/Software-Update-Integrity-Verifier.git
cd Software-Update-Integrity-Verifier
```

Inspect the files in the `Publisher/` directory for the available scripts, dependencies, and execution instructions.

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
