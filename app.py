import streamlit as st
import libtorrent as lt
import os
import time
import tempfile

st.set_page_config(page_title="PyTorrent", page_icon="🧲")

st.title("🧲 PyTorrent")
st.caption("Simple peer-to-peer BitTorrent client")

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# Create BitTorrent session once
if "session" not in st.session_state:
    st.session_state.session = lt.session()

if "handle" not in st.session_state:
    st.session_state.handle = None

# Choose torrent source
choice = st.radio(
    "Choose torrent source",
    ["Magnet Link", "Torrent File"],
    horizontal=True
)

magnet = ""
torrent_file = None

if choice == "Magnet Link":
    magnet = st.text_input("Paste magnet link")

else:
    torrent_file = st.file_uploader(
        "Upload .torrent file",
        type=["torrent"]
    )

# Start downloading
if st.button("Start Download", type="primary"):

    try:
        if choice == "Magnet Link" and magnet:
            params = lt.parse_magnet_uri(magnet)

        elif choice == "Torrent File" and torrent_file:
            with tempfile.NamedTemporaryFile(
                suffix=".torrent",
                delete=False
            ) as temp:
                temp.write(torrent_file.getvalue())
                torrent_path = temp.name

            params = lt.add_torrent_params()
            params.ti = lt.torrent_info(torrent_path)

        else:
            st.error("Please provide a magnet link or torrent file.")
            st.stop()

        params.save_path = os.path.abspath(DOWNLOAD_DIR)

        handle = st.session_state.session.add_torrent(params)

        st.session_state.handle = handle
        st.success("Download started!")

    except Exception as e:
        st.error(f"Error: {e}")


# Automatically refresh download information
@st.fragment(run_every="2s")
def download_status():

    handle = st.session_state.handle

    if handle is None:
        st.info("No active download.")
        return

    status = handle.status()

    st.subheader(status.name)

    progress = status.progress

    st.progress(progress)
    st.write(f"Progress: {progress * 100:.2f}%")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Download Speed",
        f"{status.download_rate / 1024:.1f} KB/s"
    )

    col2.metric(
        "Peers",
        status.num_peers
    )

    col3.metric(
        "Downloaded",
        f"{status.total_wanted_done / (1024 * 1024):.2f} MB"
    )

    if status.is_seeding:
        st.success("Download completed! Seeding.")

    else:
        st.info("Downloading...")


download_status()
