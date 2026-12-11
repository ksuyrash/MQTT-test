#!/usr/bin/env bash
set -eu
umask 077
if [ ! -f .env ]; then
{
echo "DB_PASSWORD=$(openssl rand -hex 16)"
echo "DB_ROOT_PASSWORD=$(openssl rand -hex 16)"
echo "MQTT_PASSWORD=$(openssl rand -hex 16)"
} > .env
fi
. ./.env
sudo docker run --rm --user 0:0 \
-e MQTT_PASSWORD="$MQTT_PASSWORD" \
-v "$PWD/mosquitto/config:/config" \
--entrypoint sh eclipse-mosquitto:2.0 \
-ec 'mosquitto_passwd -b -c /config/passwords sensor "$MQTT_PASSWORD"
chown 1883:1883 /config/passwords
chmod 600 /config/passwords'
sudo docker compose up -d --build
