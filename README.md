# VENOM OS TOOLS

**A modular Linux utility suite built with Python and CustomTkinter.**

> Version: 1.0.0 · Platform: Kali Linux, Debian, Ubuntu · License: MIT

## Features in this starter release
- Black-and-red desktop interface
- Dashboard with live CPU, RAM and disk usage
- System information
- Safe network diagnostics: ping, DNS lookup and local interface information
- SHA-256 file hashing
- Base64 encode/decode and UUID generation
- Activity log and settings page

## Requirements
- Python 3.10+
- Linux desktop environment
- Python packages in `requirements.txt`

## Installation (Kali / Debian / Ubuntu)
```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-tk

git clone https://github.com/YOUR_USERNAME/VENOM-OS-TOOLS.git
cd VENOM-OS-TOOLS

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

If CustomTkinter cannot find a display, run the app inside your normal desktop session (not a headless terminal).

## Project structure
```text
VENOM-OS-TOOLS/
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
└── venom/
    ├── __init__.py
    ├── app.py
    ├── theme.py
    ├── core/
    │   ├── __init__.py
    │   ├── system_info.py
    │   ├── network.py
    │   ├── security.py
    │   └── logging_utils.py
    └── pages/
        ├── __init__.py
        ├── dashboard.py
        ├── system_page.py
        ├── network_page.py
        ├── security_page.py
        ├── developer_page.py
        └── settings_page.py
```

## Safety
VENOM OS TOOLS is designed for local administration and authorized defensive diagnostics. It does not provide stealth, credential theft, exploitation, or unauthorized access features. Network diagnostics should only be run against systems and networks you own or have permission to test.

## Roadmap
- [x] V1.0 modular GUI foundation
- [x] Live system dashboard
- [x] Basic network diagnostics
- [x] Defensive file hash utility
- [ ] More system service controls with confirmation prompts
- [ ] Exportable diagnostic reports
- [ ] Automated tests and CI
- [ ] Packaging for Debian-based distributions

## Contributing
Issues and pull requests are welcome. Please include steps to reproduce bugs and keep changes focused.

## License
MIT. See [LICENSE](LICENSE).
