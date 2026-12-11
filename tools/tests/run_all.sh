#!/bin/sh
# Oyunun otomatik testleri. Depo kökünden çalıştır: sh tools/tests/run_all.sh
# Gerekenler: python3, playwright (python), Chrome/Chromium. Sunucu 8766'da açılır.
cd "$(dirname "$0")/../.." || exit 1
(python3 -m http.server 8766 >/dev/null 2>&1 &) ; sleep 1
# sunucu aktarması testi için iki küçük MQTT aracısı (9001, 9002)
(python3 tools/tests/mqtt_ws_broker.py 9001 >/dev/null 2>&1 &) ; (python3 tools/tests/mqtt_ws_broker.py 9002 >/dev/null 2>&1 &) ; sleep 0.5
for t in mp8 mprc mp8xl nats fire aiwall mqrelay resume lanlist; do
  echo "=== $t ==="
  timeout 300 python3 tools/tests/$t.py 2>&1 | grep -v "agent-proxy\|accounts.google\|Allowed domains\|Use the Read"
done
