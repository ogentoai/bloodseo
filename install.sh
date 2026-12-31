#!/bin/sh
# Downloads Blood SEO into this folder, and checks that it arrived whole. It needs no administrator.
#   curl -fsSL https://raw.githubusercontent.com/ogentoai/bloodseo/main/install.sh | sh
set -eu
repo=ogentoai/bloodseo
case "$(uname -s) $(uname -m)" in
  "Darwin arm64") name=bloodseo-macos-arm64 ;;
  "Linux x86_64") name=bloodseo-linux-x64 ;;
  "Linux aarch64" | "Linux arm64") name=bloodseo-linux-arm64 ;;
  *) echo "There is no ready-made Blood SEO for $(uname -s) on $(uname -m). You can build it: https://github.com/$repo/blob/main/docs/build.md" >&2; exit 1 ;;
esac
from="https://github.com/$repo/releases/${BLOODSEO_VERSION:+download/v}${BLOODSEO_VERSION:-latest/download}"
temp=$(mktemp -d); trap 'rm -rf "$temp"' EXIT
curl -fsSL "$from/$name.tar.gz" -o "$temp/$name.tar.gz"
curl -fsSL "$from/SHA256SUMS" -o "$temp/SHA256SUMS"
want=$(grep " $name.tar.gz\$" "$temp/SHA256SUMS" | cut -d' ' -f1)
if command -v sha256sum >/dev/null 2>&1; then got=$(sha256sum "$temp/$name.tar.gz"); else got=$(shasum -a 256 "$temp/$name.tar.gz"); fi
[ -n "$want" ] && [ "${got%% *}" = "$want" ] || { echo "The download is damaged. Try again." >&2; exit 1; }
tar xzf "$temp/$name.tar.gz" -C "$temp"
mv "$temp/$name/bloodseo" ./bloodseo
echo "Here is $(./bloodseo --version). Look around first:

  ./bloodseo demo

Or start with your own website:

  ./bloodseo"
