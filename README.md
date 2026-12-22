# Python Automation Projects

A collection of Python automation case studies organized by topic. Each case study has one consolidated final script.

## Projects

1. **File Handling** — create, read, and append text files.
2. **Checksum & Duplicate Finder** — calculate SHA-256 hashes and identify duplicate files.
3. **Directory Scanner** — inventory files and write a timestamped report.
4. **Empty File Cleanup** — find empty files; dry-run is the default and deletion requires explicit confirmation.
5. **Platform Surveillance** — collect CPU, memory, disk, network, and process information.
6. **Email Automation** — send an email through Gmail SMTP using environment variables.

## Requirements

- Python 3.10+
- Install the external dependency:

```bash
python3 -m pip install -r requirements.txt
```

## Run examples

```bash
python3 01-File-Handling/file_handling.py create sample.txt "Hello Python"
python3 01-File-Handling/file_handling.py read sample.txt
python3 01-File-Handling/file_handling.py append sample.txt " More text"

python3 02-Checksum-Duplicate-Finder/checksum_duplicate_finder.py /path/to/folder
python3 03-Directory-Scanner/directory_scanner.py /path/to/folder
python3 04-Empty-File-Cleanup/empty_file_cleanup.py /path/to/folder
python3 04-Empty-File-Cleanup/empty_file_cleanup.py /path/to/folder --delete

python3 05-Platform-Surveillance/platform_surveillance.py
python3 05-Platform-Surveillance/platform_surveillance.py --interval 5
```

### Email setup (optional)

Set the following environment variables before running the email project:

```bash
export GMAIL_ADDRESS="your-address@gmail.com"
export GMAIL_APP_PASSWORD="your-google-app-password"
export MAIL_RECEIVER="receiver@example.com"

python3 06-Email-Automation/email_automation.py
```

Use a Google App Password where supported, not your normal Google password. Do not commit credentials, `.env` files, logs, or personal data to GitHub. If any credential was previously placed in a public or shared file, revoke it and create a new one.

## Safety notes

- The empty-file cleanup script only reports files by default. Use `--delete` only after checking the listed paths; it asks for confirmation.
- Test scripts on sample folders before using them on important data.
- The platform surveillance script reads system information and writes reports locally.
