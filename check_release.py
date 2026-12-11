"""Verify the exact release archives on each target before publishing."""
import hashlib
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
from test_live import verify


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(target):
    windows = sys.platform == "win32"
    system = {"win32": "windows", "darwin": "macos", "linux": "linux"}[sys.platform]
    arch = {"amd64": "x64", "x86_64": "x64", "arm64": "arm64", "aarch64": "arm64"}[platform.machine().lower()]
    assert target == f"{system}-{arch}", platform.uname()
    manifest = Path("SHA256SUMS")
    assert sha256(manifest) == os.environ["CHECKSUMS"]
    sums = dict(line.split()[::-1] for line in manifest.read_text().splitlines())
    archive = Path(f"skovos-watcher-{target}" + (".zip" if windows else ".tar.gz"))
    package, = Path.cwd().glob("skovos-*.tgz")
    for asset in (archive, package):
        assert sha256(asset) == sums[asset.name], asset
    shutil.unpack_archive(archive, "standalone")
    binary = "skovos-watcher.exe" if windows else "skovos-watcher"
    verify([str(Path("standalone", binary).resolve())])
    npm = shutil.which("npm.cmd" if windows else "npm")
    prefix = Path("npm-prefix").resolve()
    subprocess.run([npm, "install", "--global", "--prefix", str(prefix), "--ignore-scripts",
                    "--no-audit", "--no-fund", "--omit=optional", str(package)], check=True)
    executable = prefix / ("skovos.cmd" if windows else "bin/skovos")
    command = [str(executable), "watch"]
    verify(command)
    demo = subprocess.run(command + ["--demo"], capture_output=True, timeout=12, check=True)
    assert b"interactive terminal" in demo.stderr


if __name__ == "__main__":
    main(sys.argv[1])
