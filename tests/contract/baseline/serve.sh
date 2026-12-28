#!/bin/sh
# BusyBox nc runs this once per HTTP connection on the private bridge.
set -eu
read -r method path protocol
while read -r header && [ "$header" != "$(printf '\r')" ]; do :; done

status='200 OK'
case "$method $path" in
    'GET /health') mark=P ;;
    'GET /v1/approval'|'GET /v1/approval?fault=1')
        if [ "$(psql -XAtw -h dummy -U reader -d postgres -c 'SELECT count(*) FROM approvals WHERE approved')" != 8 ]; then
            status='500 Internal Server Error'
            mark=E
        elif [ "$path" = '/v1/approval?fault=1' ]; then
            status='503 Service Unavailable'
            mark=F
        else
            mark=S
        fi ;;
    *) status='404 Not Found'; mark=X ;;
esac
printf '%s\n' "$mark" >> /tmp/counts
printf 'HTTP/1.1 %s\r\nContent-Length: 0\r\nConnection: close\r\n\r\n' "$status"
printf '%s\n' "$mark" >> /tmp/sent
