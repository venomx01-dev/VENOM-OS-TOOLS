# VENOM OS TOOLS

**A modular desktop utility suite for Linux system monitoring, authorized network diagnostics, and defensive developer utilities.**

> Version: 1.2.0 (development) · Primary platform: Kali Linux, Debian, Ubuntu · Python: 3.10+

## Current features

- Black-and-red CustomTkinter desktop interface
- Live CPU, memory, disk, and network-throughput dashboard
- Read-only system information and temperature when supported by the host
- Authorized network diagnostics: ping, DNS lookup, and local IPv4 discovery
- Defensive SHA-256 file-integrity calculation
- Base64 text encode/decode and UUID generation
- Local process inspection, filtering, and user-confirmed termination
- Local activity log and settings/about page

## Requirements

- Python 3.10+
- Linux desktop environment for the intended deployment
- Python packages listed in `requirements.txt`

## Installation (Kali / Debian / Ubuntu)

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-tk git

git clone https://github.com/venomx01-dev/VENOM-OS-TOOLS.git
cd VENOM-OS-TOOLS

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

Run the app inside a graphical desktop session. A headless terminal without a display server cannot show the GUI.

## Tests

Install the development dependency and run the automated core tests:

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

The GitHub Actions workflow runs the test suite on pushes and pull requests.

## Project structure

```text
VENOM-OS-TOOLS/
├── .github/workflows/tests.yml
├── tests/
│   ├── test_network.py
│   └── test_security.py
├── main.py
├── requirements.txt
├── requirements-dev.txt
├── README.md
└── venom/
    ├── app.py
    ├── theme.py
    ├── core/
    │   ├── system_info.py
    │   ├── network.py
    │   ├── security.py
    │   └── logging_utils.py
    └── pages/
        ├── dashboard.py
        ├── system_page.py
        ├── network_page.py
        ├── security_page.py
        ├── developer_page.py
        ├── process_page.py
        └── settings_page.py
```

## Safety and privacy

VENOM OS TOOLS is intended for local administration and authorized defensive diagnostics. Network tools should only be used with systems and networks you own or have permission to test. The app does not implement stealth, credential theft, exploitation, or unauthorized access. Process termination can cause loss of unsaved work and requires an explicit confirmation in the UI.

The activity log is stored locally at `~/.local/share/venom-os-tools/activity.log`.

## Roadmap

- [x] Modular GUI foundation
- [x] Live system dashboard
- [x] Basic authorized network diagnostics
- [x] Defensive file hash utility
- [x] Process inspection and confirmation-gated termination
- [ ] Exportable diagnostic reports
- [x] Core automated tests and CI baseline
- [ ] Full GUI integration tests
- [ ] Debian package and desktop launcher
- [ ] Release build and installation validation on supported Linux distributions

## Contributing

Keep changes focused, add or update tests, and include reproduction steps for bug reports.

## License

MIT. See [LICENSE](LICENSE).
