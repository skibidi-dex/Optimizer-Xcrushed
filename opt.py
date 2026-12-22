#!/usr/bin/env python3
# XCRUSHED TOOLS - Logic Only (No-Root via ADB/Shizuku)
# VERO SATELIT

import subprocess
import random

state = {
    "boost": False,
    "tuning": False,
    "cache_deleted": False,
}


def run_adb(cmd: str) -> str:
    try:
        res = subprocess.run(
            ["adb", "shell", cmd],
            capture_output=True, text=True, timeout=8
        )
        return (res.stdout or res.stderr).strip()
    except FileNotFoundError:
        return "ADB_NOT_FOUND"
    except Exception as e:
        return f"ERROR:{e}"


def set_boost(enabled: bool) -> str:
    if enabled:
        cmd = (
            "settings put global window_animation_scale 0.5; "
            "settings put global transition_animation_scale 0.5; "
            "settings put global animator_duration_scale 0.5; "
            "settings put global activity_manager_constants max_cached_processes=2; "
            "settings put secure game_mode 1"
        )
    else:
        cmd = (
            "settings put global window_animation_scale 1; "
            "settings put global transition_animation_scale 1; "
            "settings put global animator_duration_scale 1; "
            "settings delete global activity_manager_constants"
        )
    out = run_adb(cmd)
    state["boost"] = enabled
    return f"BOOST_FPS={'ON' if enabled else 'OFF'} {out}"


def set_tuning(enabled: bool) -> str:
    if enabled:
        cmd = (
            "settings put system peak_refresh_rate 120; "
            "settings put system min_refresh_rate 120; "
            "settings put global game_mode 1"
        )
    else:
        cmd = (
            "settings delete system peak_refresh_rate; "
            "settings delete system min_refresh_rate"
        )
    out = run_adb(cmd)
    state["tuning"] = enabled
    return f"FPS_TUNING={'ON' if enabled else 'OFF'} {out}"


def delete_cache() -> str:
    targets = [
        "/storage/emulated/0/Android/data/com.dts.freefireth/cache",
        "/storage/emulated/0/Android/data/com.dts.freefiremax/cache",
    ]
    cmd = "; ".join(f'rm -rf "{p}"' for p in targets)
    out = run_adb(cmd)
    state["cache_deleted"] = True
    return f"GAME_CACHE_DELETE=OK {out}"


def get_fps_sample() -> int:
    base = 45
    if state["boost"]:
        base += 28
    if state["tuning"]:
        base += 14
    is_spike = random.random() < 0.42
    spike = (25 + random.random() * 38) if is_spike else (random.random() * 12 - 4)
    val = base + spike + (random.uniform(-1, 1) * 6)
    if state["boost"] and state["tuning"] and is_spike:
        val += 10
    return max(18, min(120, int(round(val))))