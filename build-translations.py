#!/usr/bin/env python3

import argparse
import os
import os.path
import platform
import subprocess
import sys


REQUIRED_TOOLS = {
    "parseltongue.exe": "https://github.com/lordvoldem0rt/parseltongue",
    "UnrealPak.exe": "https://www.fluffyquack.com/tools/unrealpak.rar",
    "UnrealPak-With-Compression.bat": "https://www.fluffyquack.com/tools/unrealpak.rar (extract the archive)",
}

IS_WINDOWS = platform.system() == "Windows"


def check_tools():
    missing = [(t, url) for t, url in REQUIRED_TOOLS.items() if not os.path.exists(t)]
    if missing:
        print("ERROR: required tool(s) missing from project root:\n", file=sys.stderr)
        for tool, url in missing:
            print(f"  - {tool}: {url}", file=sys.stderr)
        print("\nDownload the tool(s) and place the .exe files in this directory.", file=sys.stderr)
        sys.exit(1)


def run_native(*args):
    """Invoke a Windows tool. On Linux, dispatch through wine64."""
    cmd = list(args) if IS_WINDOWS else ["wine64", *args]
    subprocess.check_call(cmd)


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.realpath(__file__)))

    check_tools()

    parser = argparse.ArgumentParser()
    parser.add_argument("version", type=str, help="Mod version, e.g. 0.4")

    args = parser.parse_args()

    target = f"FIInsteadOfEN.v.{args.version}"

    assert not os.path.exists(target) and not os.path.exists(f"{target}.pak"), f"Target {target} already exists"

    assert os.path.exists("Translated-fi/MAIN-enUS.json")
    assert os.path.exists("Translated-fi/SUB-enUS.json")

    if os.path.exists("Translated-fi/MAIN-enUS-modified.bin"):
        os.unlink("Translated-fi/MAIN-enUS-modified.bin")
    run_native("parseltongue.exe", "Translated-fi/MAIN-enUS.json")
    assert os.path.exists("Translated-fi/MAIN-enUS-modified.bin")

    if os.path.exists("Translated-fi/SUB-enUS-modified.bin"):
        os.unlink("Translated-fi/SUB-enUS-modified.bin")
    run_native("parseltongue.exe", "Translated-fi/SUB-enUS.json")
    assert os.path.exists("Translated-fi/SUB-enUS-modified.bin")

    os.makedirs(f"{target}/Phoenix/Content/Localization/WIN64")
    os.rename("Translated-fi/MAIN-enUS-modified.bin", f"{target}/Phoenix/Content/Localization/WIN64/MAIN-enUS.bin")
    os.rename("Translated-fi/SUB-enUS-modified.bin", f"{target}/Phoenix/Content/Localization/WIN64/SUB-enUS.bin")

    assert os.path.exists(f"{target}/Phoenix/Content/Localization/WIN64/MAIN-enUS.bin")
    assert os.path.exists(f"{target}/Phoenix/Content/Localization/WIN64/SUB-enUS.bin")

    run_native("UnrealPak-With-Compression.bat", target)
