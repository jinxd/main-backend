#!/usr/bin/env bash
# Run over SSH on the existing production Compose host.
set -euo pipefail
revision=${1:?expected a full commit SHA}
[[ $revision =~ ^[0-9a-f]{40}$ ]] || exit 2
cd /root/main-backend
exec 9>.deploy.lock
flock -w 120 9
repo=ghcr.io/jinxd/main-backend
service=main-backend
[[ $(docker compose config --images "$service") == "$repo:latest" ]]
container=$(docker compose ps -q "$service")
previous=$(docker inspect --format '{{.Image}}' "$container")
docker pull "$repo:$revision"
target=$(docker image inspect --format '{{.Id}}' "$repo:$revision")
[[ $(docker image inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' "$target") == "$revision" ]]
echo "Deploying $revision ($target), previous image $previous"

activate() {
    # The existing compose file uses :latest. Resolve it locally to exactly
    # the verified image, even if another build publishes during this run.
    docker tag "$1" "$repo:latest" &&
    docker compose up -d --no-deps --no-build --pull never "$service" &&
    [[ $(docker inspect --format '{{.Image}}' "$(docker compose ps -q "$service")") == "$1" ]]
}

fetch() {
    curl --fail --silent --show-error --max-time 8 --retry 4 --retry-delay 1 \
        --retry-connrefused --retry-all-errors --header 'Host: jinxd.net' "http://127.0.0.1:8080$1"
}

healthy() {
    local route html
    for route in / /apps /containeye/ /recipes/ /thoughts/ /contact /recipes/privacy; do
        html=$(fetch "$route") || return 1
        [[ "$html" == *'/assets/site.css?v='* ]] || return 1
    done
    fetch /assets/site.css >/dev/null &&
    fetch /assets/tests.webp >/dev/null &&
    fetch /.well-known/apple-app-site-association >/dev/null
}

if activate "$target" && healthy; then
    echo "Production healthy at $revision"
else
    echo "Deployment failed. Restoring $previous" >&2
    activate "$previous"
    fetch / >/dev/null
    exit 1
fi
