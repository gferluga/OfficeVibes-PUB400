# OfficeVibes-PUB400

A PUB400-compatible adaptation of [OfficeVibes/400](https://github.com/automthefurry/OfficeVibes-400), an open-source green-screen office suite written in ILE RPG IV, CL and DDS for IBM i.

This edition targets an ordinary user account on a shared IBM i system. It requires no new library, administrator profile, or *ALLOBJ authority. It uses the existing private library and IFS home directory assigned to the user.

## Tested on PUB400

![OfficeVibes/400 main menu running on IBM i 7.5 at PUB400](screenshots/officevibes-pub400.jpg)

*Live 5250 session on PUB400, December 16, 2026. The administrator label refers to the application role, not IBM i system authority.*

Initial integration test: December 16, 2026, on IBM i 7.5.

- SFTP transfer of the generated 77 source files.
- RPG compiler smoke test.
- Complete application build with no failures reported by the installer.
- Native 5250 application menu launched successfully.
- Documents and spreadsheets opened and reported working by the tester.

The remaining applications have not been individually verified. This is an experimental community adaptation, not an official PUB400 or IBM product.

## Installation

Requirements: an existing PUB400 account, an empty assigned private library for the first installation, an available ILE RPG compiler, a 5250 client, SFTP, and Python 3.10+ on your local computer.

Download or clone this repository, then run from its root (replace the example values with your own assigned user and library):

```sh
python3 scripts/configure.py --user DEMOUSER --library DEMOUSER2
```

This generates account-specific sources in `build/src/` and copy/paste commands in `build/INSTALL.txt`. No passwords are collected or stored.

**Do not upload the raw templates in `src/`.** Follow the [installation guide](docs/INSTALL-PUB400.md) and the generated commands. Use an empty library reserved for this application.

## Shared-system changes

- Use the user's assigned library and a private IFS subdirectory.
- No library creation or *PUBLIC grant.
- No system administration module, native user creation, broadcast messages, or background reminder job.
- Internal application messages remain in database files; native IBM i notifications and message-queue changes are disabled.
- The original destructive V3 data migration is excluded. This is not an upgrade tool for an existing upstream installation.

The administration menu item remains visible for upstream display compatibility but is disabled. The original user guide describes features not available in this edition.

## Credits and license

Original software: [automthefurry/OfficeVibes-400](https://github.com/automthefurry/OfficeVibes-400), MIT license.

PUB400 adaptation and integration testing: Giancarlo Ferluga, Switzerland, December 2026, with AI-assisted source adaptation and documentation.

Source snapshot: upstream commit [951cb03](https://github.com/automthefurry/OfficeVibes-400/commit/951cb03a723dbfea52cb747c9607495f07cf32f9). This package includes the adapted source files, not the upstream Python source generator.

The upstream copyright and MIT license are preserved in [LICENSE](LICENSE). No affiliation with IBM, PUB400, or the upstream maintainer is implied.
