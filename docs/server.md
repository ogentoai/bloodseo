# Run Blood SEO on a server

Then checks happen at night, your team can look too, and agents on the web can reach it. Blood SEO is one program that keeps everything in one folder. It needs no database, and the smallest machine is enough.

## 1. Install

```bash
curl -fsSL https://raw.githubusercontent.com/ogentoai/bloodseo/main/install.sh | sh
sudo mv bloodseo /usr/local/bin/
```

It uses `curl` to talk to treg and DataForSEO, and Chrome or Chromium for pages that are empty without scripts, if there is one.

## 2. Keep it running

On Linux with systemd, give it a user and a folder of its own:

```bash
sudo useradd --system --home-dir /var/lib/bloodseo --create-home bloodseo
```

Put this in `/etc/systemd/system/bloodseo.service`:

```ini
[Service]
User=bloodseo
ExecStart=/usr/local/bin/bloodseo --data /var/lib/bloodseo
Restart=always

[Install]
WantedBy=multi-user.target
```

Then start it, and read your key:

```bash
sudo systemctl enable --now bloodseo
journalctl -u bloodseo
```

## 3. Put HTTPS in front

Blood SEO only listens to its own machine, on port 7778. With [Caddy](https://caddyserver.com), one line opens it to the world with a certificate:

```bash
caddy reverse-proxy --from seo.yourcompany.com --to localhost:7778
```

Now open `https://seo.yourcompany.com/login?key=key_…` with your key. If the program in front runs on another machine, start Blood SEO with `--public`.

## With Docker

```bash
docker build -t bloodseo https://github.com/ogentoai/bloodseo.git
docker run -d --restart always -p 127.0.0.1:7778:7778 -v bloodseo:/data bloodseo
docker logs $(docker ps -q --filter ancestor=bloodseo)
```

One of the lines is the address with your key.

## The key and the token

- **Your key** starts with `key_` and opens everything: the pages, and the tools for agents. There is one key for everybody. To choose it yourself, set `BLOODSEO_KEY`.
- **The token of treg** pays. Paste it on the page **Set up**, or give it as `TREG_API_TOKEN`. It goes to treg only.
- **An account at DataForSEO** pays too, [if you have one](costs.md#your-own-account-at-dataforseo). Paste it on the page **Set up**, or give it as `DATAFORSEO_LOGIN` and `DATAFORSEO_PASSWORD`. It goes to DataForSEO only.

What you paste is in `settings.json` in the data folder, which only the user that runs Blood SEO can open.

Whoever has the key can also audit websites inside your own network, such as a test server. With `--public`, and so with Docker, that isn't possible.

## Time

"At six in the morning" is the time of the server. To choose another place, set `TZ`, such as `TZ=Europe/Amsterdam`. In the file for systemd that is the line `Environment=TZ=Europe/Amsterdam`.

## Backups and updates

- **Backup:** everything is in the data folder. Stop Blood SEO for a moment, and copy the folder.
- **Update:** run the install command again, put the new program in place of the old one, and restart it. A check that was going on continues, and isn't paid again.

## More options

`bloodseo --help` shows them all.
