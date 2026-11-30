#!/usr/bin/env python3
"""
Stream-build a standard 32-bit TWRP flashable ZIP (allowZip64=False)
for Redmi 6A (cactus) Ubuntu Touch Print3D.
"""
import argparse
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import zipfile
import zlib


class HashingWriter:
    def __init__(self, f):
        self._f = f
        self.h = hashlib.sha256()
        self.n = 0

    def write(self, b):
        self._f.write(b)
        self.h.update(b)
        self.n += len(b)
        return len(b)

    def flush(self):
        self._f.flush()

    def close(self):
        pass


def main():
    ap = argparse.ArgumentParser(description="Build Redmi 6A Print3D TWRP ZIP")
    ap.add_argument("--base-zip", required=True, help="Existing base TWRP ZIP (provides boot/vendor/userdata/tar)")
    ap.add_argument("--base-manifest", required=True, help="Path to base MANIFEST.json")
    ap.add_argument("--update-binary", required=True, help="Path to TWRP update-binary")
    ap.add_argument("--out-dir", required=True, help="Output release directory")
    ap.add_argument("--ssh-target", default=os.environ.get("PRINT3D_SSH_TARGET", "Print3D@<device-ip>"))
    ap.add_argument("--system-raw-sha256", required=True, help="Expected SHA256 of /dev/mmcblk0p36")
    ap.add_argument("--system-raw-bytes", type=int, default=2684354560)
    ap.add_argument("--zip-name", default="UbuntuTouch-Redmi6A-Print3D-TWRP-v2.1.zip")
    args = ap.parse_args()

    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_zip = out_dir / args.zip_name
    tmp_zip = out_dir / f"{args.zip_name}.tmp"
    base_manifest = json.loads(pathlib.Path(args.base_manifest).read_text(encoding="utf-8"))
    ub_bytes = pathlib.Path(args.update_binary).read_bytes().replace(b"\r\n", b"\n")

    if tmp_zip.exists():
        tmp_zip.unlink()

    sys_gz_bytes = 0
    sys_gz_sha = ""
    try:
        with zipfile.ZipFile(args.base_zip, "r") as zin, zipfile.ZipFile(tmp_zip, "w", allowZip64=False) as zout:
            for info in zin.infolist():
                if info.filename == "META-INF/com/google/android/update-binary":
                    zout.writestr("META-INF/com/google/android/update-binary", ub_bytes, compress_type=zipfile.ZIP_DEFLATED)
                elif info.filename == "META-INF/com/google/android/updater-script":
                    zout.writestr("META-INF/com/google/android/updater-script", b"# Redmi 6A Print3D Milestone v2.1\n", compress_type=zipfile.ZIP_DEFLATED)
                elif info.filename == "images/system.img.gz":
                    sys_info = zipfile.ZipInfo("images/system.img.gz", date_time=info.date_time)
                    sys_info.compress_type = zipfile.ZIP_STORED
                    sys_info.external_attr = info.external_attr
                    ssh_cmd = [
                        "ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10",
                        args.ssh_target,
                        "sudo -n dd if=/dev/mmcblk0p36 bs=1048576 status=none | gzip -6"
                    ]
                    with subprocess.Popen(ssh_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as proc:
                        with zout.open(sys_info, "w") as dst:
                            hw = HashingWriter(dst)
                            while chunk := proc.stdout.read(4 * 1024 * 1024):
                                hw.write(chunk)
                            sys_gz_bytes = hw.n
                            sys_gz_sha = hw.h.hexdigest()
                        rc = proc.wait(timeout=30)
                        assert rc == 0, f"SSH stream failed rc={rc}: {proc.stderr.read().decode(errors='replace')}"
                else:
                    new_info = zipfile.ZipInfo(info.filename, date_time=info.date_time)
                    new_info.compress_type = info.compress_type
                    new_info.external_attr = info.external_attr
                    with zin.open(info, "r") as src, zout.open(new_info, "w") as dst:
                        shutil.copyfileobj(src, dst, length=4 * 1024 * 1024)

        with zipfile.ZipFile(tmp_zip, "r") as zchk:
            assert zchk.testzip() is None, "ZIP CRC check failed!"
            dec = zlib.decompressobj(16 + zlib.MAX_WBITS)
            h_raw = hashlib.sha256()
            raw_n = 0
            with zchk.open("images/system.img.gz", "r") as sf:
                while chunk := sf.read(4 * 1024 * 1024):
                    part = dec.decompress(chunk)
                    h_raw.update(part)
                    raw_n += len(part)
                tail = dec.flush()
                h_raw.update(tail)
                raw_n += len(tail)
            assert raw_n == args.system_raw_bytes
            assert h_raw.hexdigest() == args.system_raw_sha256
        os.replace(tmp_zip, out_zip)
    except Exception:
        if tmp_zip.exists():
            tmp_zip.unlink()
        raise

    h_zip = hashlib.sha256()
    with out_zip.open("rb") as f:
        while chunk := f.read(4 * 1024 * 1024):
            h_zip.update(chunk)

    manifest = {
        "milestone": "v2.1-universal-clean-usb-serial",
        "partitions": {
            "boot": base_manifest["partitions"]["boot"],
            "vendor": base_manifest["partitions"]["vendor"],
            "system": {
                "raw_bytes": args.system_raw_bytes,
                "raw_sha256": args.system_raw_sha256,
                "gz_bytes": sys_gz_bytes,
                "gz_sha256": sys_gz_sha,
            },
        },
        "userdata": base_manifest["userdata"],
        "zip_name": out_zip.name,
        "zip_bytes": out_zip.stat().st_size,
        "zip_sha256": h_zip.hexdigest(),
    }
    (out_dir / "MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
