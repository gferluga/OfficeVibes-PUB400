# Installation on PUB400

This guide is for a shared learning server, using an ordinary account with assigned private storage.

1. Verify your assigned library using `DSPLIB LIB(your-library)`. Start with an empty library and create authority `*EXCLUDE`. Do not create a library or change global security settings.
2. Verify `CRTBNDRPG` is available using F4, then cancel with F3. Verify your IFS home exists.
3. Run `python3 scripts/configure.py --user YOURUSER --library YOURUSER2` locally. Replace both example values. The script accepts the standard PUB400 naming pattern (an account ID of up to eight letters/digits and an assigned library with a one- or two-character suffix). It rejects existing output folders to avoid accidental overwrite; use `--output` for a different fresh directory.
4. Follow the specific commands in `build/INSTALL.txt`. It includes SFTP, a small RPG smoke test, CL installer compilation, application build and launch. Connect to PUB400's SSH port 2222; see its [FAQ](https://www.pub400.com/help.html).
5. Before uploading, ensure the SFTP prompt's local directory points to the generated `build/src` and the remote directory is your private `office` subdirectory. The template sources must not be uploaded directly.
6. If any command fails, stop and inspect the detailed error (F1, DSPJOBLOG or WRKSPLF). Compiler command availability alone does not ensure a successful build.
7. Launch only after the build reports success.

SFTP transfers ASCII source bytes without changing them. The generated commands use explicit `STMFCCSID(819)` for conversion. If your system assigns a different CCSID or the copy fails, inspect the stream-file attributes and job log before continuing.

Use sample, non-sensitive data only. PUB400 has no routine backups or availability guarantee; consult its [community rules](https://pub400.com/). Keep separate backups of your sources and any test data you need. Never use other users' libraries or directories.

For an independent upstream application guide, see [the original user guide](USER-GUIDE-ORIGINAL.md). Administration, native notification and reminder functionality are disabled in this edition.
