#!/usr/bin/env python3
"""Zero-dependency OS RAM probe (Windows ctypes GlobalMemoryStatusEx / Linux /proc/meminfo)."""

import ctypes
import json
import platform
import sys


def get_windows_ram() -> dict:
    from ctypes import wintypes

    class MEMORYSTATUSEX(ctypes.Structure):
        _fields_ = [
            ("dwLength", wintypes.DWORD),
            ("dwMemoryLoad", wintypes.DWORD),
            ("ullTotalPhys", ctypes.c_uint64),
            ("ullAvailPhys", ctypes.c_uint64),
            ("ullTotalPageFile", ctypes.c_uint64),
            ("ullAvailPageFile", ctypes.c_uint64),
            ("ullTotalVirtual", ctypes.c_uint64),
            ("ullAvailVirtual", ctypes.c_uint64),
            ("ullAvailExtendedVirtual", ctypes.c_uint64),
        ]

    stat = MEMORYSTATUSEX()
    stat.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat)):
        return {
            "os": "Windows",
            "total_gb": round(stat.ullTotalPhys / (1024 ** 3), 2),
            "avail_gb": round(stat.ullAvailPhys / (1024 ** 3), 2),
            "memory_load_pct": int(stat.dwMemoryLoad),
        }
    return {"os": "Windows", "error": "GlobalMemoryStatusEx failed"}


def get_linux_ram() -> dict:
    info = {}
    with open("/proc/meminfo", "r", encoding="utf-8") as fh:
        for line in fh:
            key, _, rest = line.partition(":")
            parts = rest.strip().split()
            if parts and parts[0].isdigit():
                info[key] = int(parts[0])  # kB
    total_kb = info.get("MemTotal", 0)
    avail_kb = info.get("MemAvailable", info.get("MemFree", 0))
    return {
        "os": "Linux",
        "total_gb": round(total_kb / (1024 ** 2), 2),
        "avail_gb": round(avail_kb / (1024 ** 2), 2),
        "memory_load_pct": round((1 - (avail_kb / total_kb)) * 100) if total_kb else None,
    }


def get_ram_info() -> dict:
    system = platform.system()
    if system == "Windows":
        return get_windows_ram()
    if system == "Linux":
        return get_linux_ram()
    return {"os": system, "error": "Unsupported OS for zero-dep probe"}


if __name__ == "__main__":
    result = get_ram_info()
    print(json.dumps(result, indent=2))
    if "error" in result:
        sys.exit(1)
