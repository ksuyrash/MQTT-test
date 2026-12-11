
#!/usr/bin/env bash

set -eu

mysql_id=$(sudo docker compose ps -q mysql)

sudo docker exec "$mysql_id" sh -c 'MYSQL_PWD="$MYSQL_PASSWORD" exec mysql -u"$MYSQL_USER" -D iot --table -e "SELECT measured_at, random_value, TIMESTAMPDIFF(SECOND, LAG(measured_at) OVER (ORDER BY measured_at), measured_at) AS interval_seconds FROM measurements ORDER BY measured_at;"'

