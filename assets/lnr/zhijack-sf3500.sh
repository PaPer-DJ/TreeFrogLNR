#!/bin/sh
# TreeFrogLNR v0.1.0-beta.5 for SF3500, diagnostics D10 with D7 log levels.
# Original zhijack.sh for sf3500 — GENERATED from hijack/zhijack.tpl.sh by
# build_release.sh. Do not edit on the SD; edit the template and regenerate.
#
# Reached via stock boot: rkgame (verified, untouched) -> setting.xml autorun ->
# libemu_tfhijack.so forks this script (rkgame stays alive, keeping the
# cubevol gpio -> /tmp/joy_key input pipeline up). Everything device-specific
# is HARDCODED below — no runtime device detection. /tmp/tfdevice.env is still
# written because picoarch and the standalone frontends (pcsx4all, lgpt,
# pico286) read it.
mkdir /tmp/zhijack.lock 2>/dev/null || exit 0

# Never inherit the stock launcher's SD-card working directory.  USB mode
# must unmount /mnt/sdcard before exporting its block device; a shell (or
# child launcher) whose cwd is on that filesystem makes umount fail with
# EBUSY even after the UI has exited.
cd / || exit 1

# Re-exec the launcher from RAM.  BusyBox ash keeps the file descriptor for
# the script it is interpreting; if this remains the SD copy, USB mode cannot
# unmount the card even after all child processes exit.
if [ "${TF_ZHIJACK_RAM:-0}" != 1 ]; then
    cp "$0" /tmp/treefrog-zhijack.sh 2>/dev/null || exit 1
    chmod 700 /tmp/treefrog-zhijack.sh 2>/dev/null || exit 1
    # The RAM copy must be able to reacquire the single-instance lock.
    rm -rf /tmp/zhijack.lock 2>/dev/null
    TF_ZHIJACK_RAM=1 exec /bin/sh /tmp/treefrog-zhijack.sh
    exit 1
fi

# D7. Read the log level only at boot, after a child returns, and before
# a launch. Do not monitor settings or the SD log directory during gameplay.
LOG_DIR=/mnt/sdcard/cubegm/logs
LOG=$LOG_DIR/zhijack.log
LOG_LIMIT=131072
D7_LOG_READY=0
D7_LEVEL=0
D7_SINK=/dev/null
export LNR7_LOG_POLICY=v1
d7_refresh() {
    D7_LEVEL=0
    if [ -r /mnt/sdcard/frogui/settings.txt ]; then
        D7_LEVEL=$(sed -n 's/^lnr_logs=//p' /mnt/sdcard/frogui/settings.txt 2>/dev/null | head -n 1 | tr -d '\r')
    fi
    case "$D7_LEVEL" in 1|2|3) ;; *) D7_LEVEL=0 ;; esac
    D7_SINK=/dev/null
    if [ "$D7_LEVEL" = 3 ]; then
        if [ "$D7_LOG_READY" = 0 ]; then
            mkdir -p "$LOG_DIR" || return 0
            mv "$LOG" "$LOG.prev" 2>/dev/null
            : > "$LOG"
            D7_LOG_READY=1
        fi
        D7_SINK=/tmp/treefrog_ui.log
    fi
}
d7_after() {
    D7_PREV=$D7_LEVEL
    d7_refresh
    # Code and child type only. No path, game name or log rotation.
    if [ "$D7_LEVEL" != 0 ] && [ "$2" != 0 ]; then
        mkdir -p "$LOG_DIR" || return 0
        printf 'TreeFrogLNR v0.1.0-beta.5 | %s | rc=%s\n' "$1" "$2" > "$LOG_DIR/lnr10-error.txt"
    fi
}
d7_refresh
log_event() {
    [ "$D7_LEVEL" = 3 ] || return 0
    LOG_SIZE=$(wc -c < "$LOG" 2>/dev/null)
    [ -n "$LOG_SIZE" ] && [ "$LOG_SIZE" -lt "$LOG_LIMIT" ] || return
    LOG_REMAINING=$((LOG_LIMIT-LOG_SIZE))
    printf '%s %s\n' "$(date '+%Y-%m-%d %H:%M:%S' 2>/dev/null)" "$*" | head -c "$LOG_REMAINING" >> "$LOG"
}
[ "$D7_LEVEL" != 3 ] || log_event "=== zhijack boot [sf3500] pid=$$ ==="
sync

# SF3500 saved clock. The handheld cannot count time spent powered off.
# Run once per boot, including when a successful offline update re-execs us.
lnr_boot_offset() {
    lnr_sec=
    lnr_min=
    if [ -r /mnt/sdcard/frogui/settings.txt ]; then
        lnr_cr=$(printf '\r')
        while IFS= read -r lnr_line || [ -n "$lnr_line" ]; do
            case "$lnr_line" in
                rtc_bump_seconds=*|rtc_bump_minutes=*) ;;
                *) continue ;;
            esac
            lnr_value=${lnr_line#*=}
            lnr_value=${lnr_value%"$lnr_cr"}
            case "$lnr_value" in ''|*[!0-9]*) continue ;; esac
            # Strip leading zeroes before BusyBox evaluates decimal arithmetic.
            lnr_value=${lnr_value#"${lnr_value%%[!0]*}"}
            [ -n "$lnr_value" ] || lnr_value=0
            [ "${#lnr_value}" -le 5 ] || continue
            case "$lnr_line" in
                rtc_bump_seconds=*) [ "$lnr_value" -gt 86400 ] || lnr_sec=$((lnr_value / 5 * 5)) ;;
                rtc_bump_minutes=*) [ "$lnr_value" -gt 1440 ] || lnr_min=$lnr_value ;;
            esac
        done < /mnt/sdcard/frogui/settings.txt
    fi
    if [ -n "$lnr_sec" ]; then RTC_BUMP_SEC=$lnr_sec
    elif [ "${lnr_min:-0}" -gt 0 ]; then RTC_BUMP_SEC=$((lnr_min * 60))
    else RTC_BUMP_SEC=5
    fi
}

lnr_boot_time() {
    [ ! -e /tmp/lnr-sf3500-clock.done ] || return 0
    lnr_boot_offset
    if [ -f "$TIME_FILE_REG" ]; then
        LAST_SAVED_CLK=$(cat "$TIME_FILE_REG" 2>/dev/null | tr -d '\r')
    else
        LAST_SAVED_CLK='2026-10-10 12:00:00'
        RTC_BUMP_SEC=0
    fi
    RTC_EPOCH=$(date -d "$LAST_SAVED_CLK" +%s 2>/dev/null)
    case "$RTC_EPOCH" in ''|*[!0-9]*) return 1 ;; esac
    [ "$RTC_EPOCH" -gt 0 ] && [ "$RTC_EPOCH" -le "$((2147483647 - RTC_BUMP_SEC))" ] || return 1
    RTC_TARGET=$((RTC_EPOCH + RTC_BUMP_SEC))
    date -s "@$RTC_TARGET" >/dev/null 2>&1 || return 1
    : > /tmp/lnr-sf3500-clock.done
    if [ "$RTC_BUMP_SEC" -gt 0 ] || [ ! -f "$TIME_FILE_REG" ]; then
        if date '+%Y-%m-%d %H:%M:%S' > "$TIME_FILE_REG.lnr" 2>/dev/null &&
            [ -s "$TIME_FILE_REG.lnr" ] && mv -f "$TIME_FILE_REG.lnr" "$TIME_FILE_REG"; then
            sync
        else
            rm -f "$TIME_FILE_REG.lnr"
            return 1
        fi
    fi
    [ "$D7_LEVEL" != 3 ] || log_event "Clock restored, boot offset $RTC_BUMP_SEC s"
}
TIME_FILE_REG=/mnt/sdcard/cubegm/time_save.txt
lnr_boot_time || { [ "$D7_LEVEL" != 3 ] || log_event "Clock could not be restored or saved"; }

# Offline updates: users drop the official update.zip into the SD-card root.
# Run a /tmp copy so the updater can atomically replace its own
# installed file. Status 10 means success: restart through the newly installed
# device launcher. Failures keep both the current installation and update ZIP.
if [ -f /mnt/sdcard/cubegm/tfupdate.sh ]; then
    cp /mnt/sdcard/cubegm/tfupdate.sh /tmp/tfupdate.sh 2>/dev/null
    if [ -f /tmp/tfupdate.sh ]; then
        sh /tmp/tfupdate.sh sf3500
        UPDATE_RC=$?
        if [ "$UPDATE_RC" = 10 ]; then
            [ "$D7_LEVEL" != 3 ] || log_event "offline update installed; restarting launcher"
            rm -rf /tmp/zhijack.lock
            exec /mnt/sdcard/cubegm/zhijack.sh
            exit 1
        elif [ "$UPDATE_RC" != 0 ]; then
            [ "$D7_LEVEL" != 3 ] || log_event "offline update failed rc=$UPDATE_RC; continuing current version"
        fi
    fi
fi

# Freeze icube (the respawner), THEN kill rkgame. Devices that boot through
# icube (R36SX, SF3000, GB350) respawn any killed rkgame, and the fresh
# instance redraws the stock menu over our frames (flicker/ghosting); a merely
# frozen rkgame (SIGSTOP) glitched the display too. Frozen icube = no respawn;
# dead rkgame = nothing reacting to SELECT+START (its stock exit-game hotkey).
# On rkgame-direct devices (SF3500/HD/SF3100) there is no icube: STOP no-ops.
kill -STOP $(pidof icube) 2>/dev/null
killall rkgame 2>/dev/null
[ "$D7_LEVEL" != 3 ] || log_event "icube frozen, rkgame killed"

cat > /tmp/tfdevice.env <<EOF
TF_DEVICE=SF3500
TF_PANEL_W=854
TF_PANEL_H=480
TF_UI_SCALE=150
TF_ASPECT_NUM=16
TF_ASPECT_DEN=9
TF_ROTATE=90
TF_PRESENT=dispframe
TF_DRIVER=/mnt/sdcard/cubegm/driver_sf3500.so
EOF
export TF_DEVICE=SF3500 TF_PANEL_W=854 TF_PANEL_H=480 TF_UI_SCALE=150

# Some "SF3000"-branded units are really SF3500-class hardware (the "v3" / HDMI
# variant): same 854x480 panel geometry, but the SF3500 audio+display driver. The
# reliable tell is the stock driver.so format: classic SF3000 ships a PLAIN ELF
# driver, SF3500-class ships an ENCRYPTED one. If we're booting as SF3000 but the
# stock driver is encrypted, switch to driver_sf3500.so. Otherwise the classic
# SF3000 driver's audio (AUDDEC/I2SO) init fails on this hardware and picoarch
# SIGSEGVs on the NULL sound handle (+0x270) → black-screen boot loop.
if [ "$TF_DEVICE" = SF3000 ] && [ -f /mnt/sdcard/cubegm/driver_sf3500.so ] && \
   [ "$(head -c4 /mnt/sdcard/cubegm/driver.so 2>/dev/null)" != "$(printf '\177ELF')" ]; then
    sed -i -e 's/^TF_DEVICE=.*/TF_DEVICE=SF3500/' \
           -e 's|^TF_DRIVER=.*|TF_DRIVER=/mnt/sdcard/cubegm/driver_sf3500.so|' /tmp/tfdevice.env
    export TF_DEVICE=SF3500
    [ "$D7_LEVEL" != 3 ] || log_event "SF3000 with encrypted (SF3500-class) driver detected; using driver_sf3500.so"
fi


[ "$D7_LEVEL" != 3 ] || log_event "processes at boot: $(ps 2>&1)"
sync

export LD_LIBRARY_PATH=/mnt/sdcard/cubegm/lib:/mnt/sdcard/cubegm/usr/lib:$LD_LIBRARY_PATH

# CPU: force max-performance governor (helps every emulator).
for g in /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor; do
    [ -w "$g" ] && echo performance > "$g" 2>/dev/null
done
for c in /sys/devices/system/cpu/cpu*/cpufreq; do
    mx=$(cat "$c/cpuinfo_max_freq" 2>/dev/null)
    [ -n "$mx" ] && [ -w "$c/scaling_min_freq" ] && echo "$mx" > "$c/scaling_min_freq" 2>/dev/null
done
[ "$D7_LEVEL" != 3 ] || log_event "CPU frequency policy after performance request:"
for c in /sys/devices/system/cpu/cpu*/cpufreq; do
    [ "$D7_LEVEL" != 3 ] || log_event "$c governor=$(cat "$c/scaling_governor" 2>/dev/null) cur=$(cat "$c/scaling_cur_freq" 2>/dev/null) min=$(cat "$c/scaling_min_freq" 2>/dev/null) max=$(cat "$c/scaling_max_freq" 2>/dev/null) hwmax=$(cat "$c/cpuinfo_max_freq" 2>/dev/null)"
done

# Input: cubevol (reads gpio -> /tmp/joy_key shm) must be up; picoarch reads the shm.
pidof cubevol >/dev/null 2>&1 || { [ -x /usr/bin/cubevol ] && /usr/bin/cubevol & }
sleep 0.5

# D6: keep the user's existing Disable Sleep preference. Use the shipped
# helper's single-instance mode at boot/launch boundaries only. No recurring
# watcher, no change to kernel security settings and no new system services.
TF_NOSLEEP_ADDRS="0x406d44:0xac62bb78 0x40703c:0xae02bb78 0x406b70:0xac44bb78 0x406d8c:0x0c10162b"
LNR6_NOSLEEP=off
d6_seen=
d6_once() {
    [ "$LNR6_NOSLEEP" != off ] || return 0
    d6_target=$(pidof cubevol 2>/dev/null)
    # Avoid acting on an ambiguous or absent service. Try on next handoff.
    case "$d6_target" in
        ''|0|1) LNR6_NOSLEEP=pending; return 0 ;;
        *[!0-9]*) LNR6_NOSLEEP=ambiguous; return 0 ;;
    esac
    if [ "$d6_seen" = "$d6_target" ]; then
        LNR6_NOSLEEP=once
        return 0
    fi
    if [ ! -f /mnt/sdcard/cubegm/nosleep ]; then
        LNR6_NOSLEEP=missing
        return 0
    elif [ ! -x /mnt/sdcard/cubegm/nosleep ]; then
        LNR6_NOSLEEP=not_exec
        return 0
    fi
    if [ -x /mnt/sdcard/cubegm/nosleep ] &&
        /mnt/sdcard/cubegm/nosleep "$d6_target" $TF_NOSLEEP_ADDRS >/dev/null 2>&1; then
        d6_seen="$d6_target"
        LNR6_NOSLEEP=once
    else
        LNR6_NOSLEEP=failed
    fi
    [ "$D7_LEVEL" != 3 ] || log_event "D6 disable_sleep=$LNR6_NOSLEEP"
    return 0
}
if [ -n "$TF_NOSLEEP_ADDRS" ] && grep -q '^disable_sleep=on' /mnt/sdcard/frogui/settings.txt 2>/dev/null; then
    LNR6_NOSLEEP=pending
    d6_once
fi
export LNR6_NOSLEEP

PICOARCH=/mnt/sdcard/cubegm/picoarch
PICOARCH_HI=/mnt/sdcard/cubegm/picoarch_hi
FROGUI_CORE=/mnt/sdcard/cubegm/cores/frogui_libretro.so
LAUNCH=/mnt/sdcard/cubegm/frogui_launch.txt

# LNR D6. Verify the protocol once, before any game runs. The stock
# launch path stays available after an incomplete copy or a partial restore.
LNR5_SUPERVISOR=legacy
LNR10_FRONTENDS=0
if [ "$TF_DEVICE" = SF3500 ]; then
    d9_normal=$("$PICOARCH" --help 2>/dev/null)
    d9_high=$("$PICOARCH_HI" --help 2>/dev/null)
    case "$d9_normal" in
      *LNR6_EVENT_V1*) case "$d9_high" in
          *LNR6_EVENT_V1*) LNR5_SUPERVISOR=wait-v1 ;;
      esac ;;
    esac
    case "$d9_normal" in
      *LNR10_TURBO_V1*) case "$d9_high" in
          *LNR10_TURBO_V1*) LNR10_FRONTENDS=1 ;;
      esac ;;
    esac
    unset d9_normal d9_high
fi
export LNR10_FRONTENDS
export LNR5_SUPERVISOR
export LNR6_LAUNCHER=event-v1
[ "$D7_LEVEL" != 3 ] || log_event "beta.5 supervisor=$LNR5_SUPERVISOR frontends=$LNR10_FRONTENDS disable_sleep=$LNR6_NOSLEEP"

process_running() {
    [ -r "/proc/$1/status" ] || return 1
    kill -0 "$1" 2>/dev/null || return 1
    ! grep -q '^State:[[:space:]]*Z' "/proc/$1/status"
}

ITER=0
LAUNCH_PENDING=0
while true; do
    ITER=$((ITER+1))
    if [ "$ITER" -gt 1 ]; then d6_once; fi

    if [ "$LAUNCH_PENDING" = 1 ] && [ -s "$LAUNCH" ]; then
        [ "$D7_LEVEL" != 3 ] || log_event "queued launch request at UI-loop start iter=$ITER: $(sed -n '1,3p' "$LAUNCH" | tr '\n' '|')"
    else
        if [ -s "$LAUNCH" ]; then
            [ "$D7_LEVEL" != 3 ] || log_event "stale launch request at UI-loop start iter=$ITER: $(sed -n '1,3p' "$LAUNCH" | tr '\n' '|')"
        fi
        rm -f "$LAUNCH"
        killall rkgame 2>/dev/null
        [ "$D7_LEVEL" != 3 ] || log_event "--- iter $ITER: frogui ---"
        if [ "$D7_LEVEL" = 3 ]; then : > "$D7_SINK"; fi
        # Keep child stdout off the SD. USB mode must be able to unmount it.
        "$PICOARCH" "$FROGUI_CORE" "$FROGUI_CORE" >> "$D7_SINK" 2>&1 &
        UI_PID=$!
        if [ "$LNR5_SUPERVISOR" != wait-v1 ]; then
            [ "$D7_LEVEL" != 3 ] || log_event "ui started pid=$UI_PID iter=$ITER"
            while process_running "$UI_PID"; do
                if [ -s "$LAUNCH" ]; then
                    [ "$D7_LEVEL" != 3 ] || log_event "frogui launch request detected ui_pid=$UI_PID; stopping UI immediately"
                    kill -TERM "$UI_PID" 2>/dev/null
                    sleep 0.1
                    process_running "$UI_PID" && kill -KILL "$UI_PID" 2>/dev/null
                    break
                fi
                sleep 0.2
            done
        fi
        wait "$UI_PID"
        RC=$?
        d7_after menu "$RC"
        date "+%Y-%m-%d %H:%M:%S" 2>/dev/null > "$TIME_FILE_REG"
        sync
        if [ "$D7_LEVEL" = 3 ] && [ "$D7_PREV" = 3 ] && [ "$RC" != 0 ]; then
            mkdir -p /mnt/sdcard/cubegm/logs
            tail -c 65536 "$D7_SINK" > "$LOG_DIR/last_picoarch_crash.log"
            [ -f /tmp/j2me_memory.log ] && cp /tmp/j2me_memory.log /mnt/sdcard/cubegm/logs/j2me_memory.log
            sync
        fi
        [ "$D7_LEVEL" != 3 ] || log_event "frogui exited pid=$UI_PID rc=$RC"
    fi
    LAUNCH_PENDING=0

        if [ -f "$LAUNCH" ]; then
            LAUNCH_KIND=$(sed -n '1p' "$LAUNCH")
            [ "$D7_LEVEL" != 3 ] || log_event "launch file detected kind=$LAUNCH_KIND line1=$(sed -n '1p' "$LAUNCH") line2=$(sed -n '2p' "$LAUNCH") line3=$(sed -n '3p' "$LAUNCH")"
            if [ "$LAUNCH_KIND" = standalone ]; then
            BIN_PATH=$(sed -n '2p' "$LAUNCH")
            ARG_PATH=$(sed -n '3p' "$LAUNCH")
            rm -f "$LAUNCH"
            sleep 0.3
            [ "$D7_LEVEL" != 3 ] || log_event "--- iter $ITER: standalone [$BIN_PATH] ---"
            [ "$D7_LEVEL" != 3 ] || log_event "standalone stat: $(ls -l "$BIN_PATH" 2>/dev/null)"
            if [ -n "$ARG_PATH" ]; then
                case "$BIN_PATH" in
                    *.sh) /bin/sh "$BIN_PATH" "$ARG_PATH" >> "$D7_SINK" 2>&1 & STANDALONE_PID=$! ;;
                    *)    "$BIN_PATH" "$ARG_PATH" >> "$D7_SINK" 2>&1 & STANDALONE_PID=$! ;;
                esac
            else
                case "$BIN_PATH" in
                    *.sh) /bin/sh "$BIN_PATH" >> "$D7_SINK" 2>&1 & STANDALONE_PID=$! ;;
                    *)    "$BIN_PATH" >> "$D7_SINK" 2>&1 & STANDALONE_PID=$! ;;
                esac
            fi
            while process_running "$STANDALONE_PID"; do
                if [ -s "$LAUNCH" ]; then
                    [ "$D7_LEVEL" != 3 ] || log_event "standalone frontend requested next launch; stopping pid=$STANDALONE_PID"
                    kill -TERM "$STANDALONE_PID" 2>/dev/null
                    sleep 0.1
                    process_running "$STANDALONE_PID" && kill -KILL "$STANDALONE_PID" 2>/dev/null
                    break
                fi
                sleep 0.2
            done
            wait "$STANDALONE_PID"
            STANDALONE_RC=$?
            d7_after app "$STANDALONE_RC"
            if [ -s "$LAUNCH" ]; then
                LAUNCH_PENDING=1
                [ "$D7_LEVEL" != 3 ] || log_event "standalone frontend returned a FrogUI launch request; handling it without another UI start"
            fi
            [ "$D7_LEVEL" != 3 ] || log_event "standalone child exited pid=$STANDALONE_PID rc=$STANDALONE_RC"
            if [ "$D7_LEVEL" = 3 ] && [ "$D7_PREV" = 3 ]; then
                tail -c 65536 "$D7_SINK" > "$LOG_DIR/last_standalone.log" 2>/dev/null
            fi
            date "+%Y-%m-%d %H:%M:%S" 2>/dev/null > "$TIME_FILE_REG"
            sync
            sleep 0.2
            continue
        fi
        CORE_PATH=$(sed -n '1p' "$LAUNCH")
        killall rkgame 2>/dev/null
        ROM_PATH=$(sed -n '2p' "$LAUNCH")
        rm -f "$LAUNCH"
        if [ -n "$CORE_PATH" ] && [ -n "$ROM_PATH" ]; then
            sleep 0.3
            d6_once
            BIN="$PICOARCH"
            case "$CORE_PATH" in
                *gpsp*|*pcsx*|*ps1*|*ppsspp*) [ -f "$PICOARCH_HI" ] && BIN="$PICOARCH_HI" ;;
            esac
            [ "$D7_LEVEL" != 3 ] || log_event "core/ROM start iter=$ITER core=$CORE_PATH rom=$ROM_PATH frontend=$BIN"
            [ "$D7_LEVEL" != 3 ] || log_event "launcher pid=$$ exe=$(readlink /proc/$$/exe 2>/dev/null)"
            [ "$D7_LEVEL" != 3 ] || log_event "bin stat: $(ls -l "$BIN" 2>/dev/null)"
            [ "$D7_LEVEL" != 3 ] || log_event "core stat: $(ls -l "$CORE_PATH" 2>/dev/null)"
            [ "$D7_LEVEL" != 3 ] || log_event "rom stat: $(ls -l "$ROM_PATH" 2>/dev/null)"
            [ "$D7_LEVEL" != 3 ] || log_event "device env: $(tr '\n' ' ' < /tmp/tfdevice.env 2>/dev/null)"
            if [ "$LNR5_SUPERVISOR" != wait-v1 ]; then
                [ "$D7_LEVEL" != 3 ] || log_event "pre-game processes: $(ps 2>&1)"
            fi
            # Record the exact child executable/PID; stock rkgame and the
            # TreeFrogUI child can otherwise produce indistinguishable driver
            # messages in the shared log.
            if [ "$D7_LEVEL" = 3 ]; then : > "$D7_SINK"; fi
            "$BIN" "$CORE_PATH" "$ROM_PATH" >> "$D7_SINK" 2>&1 &
            GAME_PID=$!
            if [ "$LNR5_SUPERVISOR" != wait-v1 ]; then
                GAME_EXE=
                if [ "$D7_LEVEL" = 3 ]; then GAME_EXE=$(readlink "/proc/$GAME_PID/exe" 2>/dev/null); fi
                [ "$D7_LEVEL" != 3 ] || log_event "game pid=$GAME_PID exe=$GAME_EXE"
                [ "$D7_LEVEL" != 3 ] || log_event "game cmdline: $(tr '\0' ' ' < /proc/$GAME_PID/cmdline 2>/dev/null)"
                [ "$D7_LEVEL" != 3 ] || log_event "game status: $(tr '\n' ' ' < /proc/$GAME_PID/status 2>/dev/null)"
                while process_running "$GAME_PID"; do
                    if [ -s "$LAUNCH" ]; then
                        [ "$D7_LEVEL" != 3 ] || log_event "game frontend requested next launch; stopping pid=$GAME_PID"
                        kill -TERM "$GAME_PID" 2>/dev/null
                        sleep 0.1
                        process_running "$GAME_PID" && kill -KILL "$GAME_PID" 2>/dev/null
                        break
                    fi
                    sleep 0.2
                done
            fi
            wait "$GAME_PID"
            GRC=$?
            d7_after picoarch "$GRC"
            # A normal return to FrogUI uses exec, keeping GAME_PID. When
            # that UI requests another launch, D6 exits and leaves the SD
            # request intact for LAUNCH_PENDING below.
            date "+%Y-%m-%d %H:%M:%S" 2>/dev/null > "$TIME_FILE_REG"
            sync
            if [ -s "$LAUNCH" ]; then
                LAUNCH_PENDING=1
                [ "$D7_LEVEL" != 3 ] || log_event "game frontend returned a FrogUI launch request; handling it without another UI start"
            fi
            [ "$D7_LEVEL" != 3 ] || log_event "core child exited pid=$GAME_PID rc=$GRC core=$CORE_PATH rom=$ROM_PATH"
            if [ "$D7_LEVEL" = 3 ] && [ "$D7_PREV" = 3 ]; then
                tail -c 65536 "$D7_SINK" > "$LOG_DIR/last_game.log" 2>/dev/null
            fi
        fi
    fi
    sleep 0.2
done
