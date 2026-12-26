# PyTorrent

### A Simple BitTorrent Client Built with Python

PyTorrent is a lightweight, beginner-friendly BitTorrent client built using Python, Streamlit, and the `libtorrent` library.

The project provides a simple graphical interface for downloading and managing files through the BitTorrent peer-to-peer (P2P) protocol.

Instead of downloading a file from a single central server, BitTorrent allows users to download pieces of a file from multiple peers in the network and combine them into the complete file.

<center>
<img src="images/image-91.png" alt="Logo" width="600" />
<center>
## Features

- **Torrent Downloads:** Download files using `.torrent` files.
- **Magnet Links:** Support for downloading through magnet links (if enabled in the current implementation).
- **Peer-to-Peer Sharing:** Connect with other peers participating in the same torrent.
- **Download Progress:** Monitor download progress through the Streamlit interface.
- **Download Management:** Select and manage your download destination.
- **Simple Interface:** User-friendly interface built with Streamlit.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | User interface |
| libtorrent | BitTorrent protocol and peer communication |
| uv | Python dependency and environment management |

## How It Works

1. The user provides a `.torrent` file or magnet link.
2. PyTorrent reads the torrent information.
3. The BitTorrent engine discovers available peers through trackers and other supported discovery mechanisms.
4. The client connects to peers and downloads file pieces.
5. Downloaded pieces are verified and assembled into the complete file.
6. The completed file is saved to the selected destination.

---

# Installation Guide

Follow these steps to download, install, and run PyTorrent locally.

## 1. Prerequisites

Before installing, make sure you have:

- Git
- Python 3.13 (64-bit recommended)
- uv package manager

**Why Python 3.13?**

The project uses `libtorrent`, which provides prebuilt Python 3.13 wheels for supported platforms. Python 3.14 is not currently covered by the listed `libtorrent` 2.1.3 wheels.

## 2. Install uv

uv is a fast Python package and project manager.

**Windows (PowerShell):**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify the installation:

```powershell
uv --version
```

Official documentation: https://docs.astral.sh/uv/

## 3. Clone the Repository

Open your terminal and run:

```bash
git clone https://github.com/laafir/PyTorrent_lib.git
```

Navigate into the project directory:

```bash
cd PyTorrent_lib
```

Replace `YOUR_REPOSITORY_URL` with the actual GitHub repository URL.

## 4. Set Up Python

Install Python 3.13 using uv:

```bash
uv python install 3.13
```

Select Python 3.13 for the project:

```bash
uv python pin 3.13
```

## 5. Install Dependencies

If the repository contains `pyproject.toml` and `uv.lock`, run:

```bash
uv sync
```

This creates a project-specific virtual environment and installs the required dependencies.

If you are setting up the project for the first time and have not added dependencies yet, use:

```bash
uv add streamlit libtorrent==2.1.3
```

Do not run this second command if the dependencies are already defined in the project.

## 6. Verify libtorrent

Check whether the BitTorrent library is installed correctly:

```bash
uv run python -c "import libtorrent as lt; print(lt.version)"
```

If a version is displayed, the import is working.

## 7. Run PyTorrent

Start the application:

```bash
uv run streamlit run app.py
```

Streamlit will start the local application and display a URL in your terminal.

Open the displayed local URL in your browser.

---

## Troubleshooting

### ModuleNotFoundError: No module named 'libtorrent'

Make sure you installed the dependencies using:

```bash
uv sync
```

Then verify:

```bash
uv run python -c "import libtorrent"
```

### No matching distribution found

This usually indicates an incompatible Python version or platform.

Check the Python version:

```bash
uv run python --version
```

Use Python 3.13 and a supported platform architecture.

### Streamlit command not found

Run Streamlit through uv:

```bash
uv run streamlit run app.py
```

### Dependencies are not updating

Synchronize the environment again:

```bash
uv sync
```

---

## Project Structure

```text
PyTorrent_lib/
│
├── app.py
├── pyproject.toml
├── uv.lock
├── .python-version
│
├── downloads/
│
└── README.md
```

*The exact structure may differ depending on the repository version.*

## Disclaimer

PyTorrent is an educational project developed to explore the BitTorrent protocol and peer-to-peer networking.

Use it to download and share content that you have the legal right to access. The project does not host or provide copyrighted content.

## Contributing

Contributions, bug reports, and suggestions are welcome!

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Submit a pull request.

**Built with Python, powered by peer-to-peer networking.**
