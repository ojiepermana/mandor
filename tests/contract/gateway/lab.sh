#!/bin/sh
set -eu
cd "$(dirname "$0")"
case ${1:-smoke} in
    build) exec docker buildx build --load --tag mandor-scp0002 . ;;
    b01|smoke|full) ;;
    *) echo "usage: ./lab.sh [build|b01|smoke|full]" >&2; exit 2 ;;
esac
exec docker run --rm --read-only --network none --tmpfs /tmp \
    --mount type=volume,destination=/state --cap-drop ALL --cap-add SETUID --cap-add SETGID \
    --name "${LAB_NAME:-mandor-scp0002-run}" mandor-scp0002 "${1:-smoke}"
