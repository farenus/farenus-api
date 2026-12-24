# farenus-api

Backend API dla farenus-network.

## Konfiguracja

Konfiguracja jest wczytywana ze zmiennych środowiskowych zapisanych w pliku `.env` (patrz `config.py`).

## Uruchomienie lokalne

```bash
git clone https://github.com/farenus/farenus-api.git
cd farenus-api

uv sync
cp .env.example .env

uv run uvicorn farenus_api.main:app --reload
```

API działa pod `http://127.0.0.1:8000`, dokumentacja znajduje się pod `/docs`.

## Klucze API

Skrypt generujący klucz uwierzytelniający wraz z przypisanymi uprawnieniami:

```bash
uv run python scripts/add_key.py <name> <scopes>
```

## Wdrożenie na serwer

### Instalacja

```bash
curl -LsSf https://astral.sh/uv/install.sh | UV_UNMANAGED_INSTALL=/usr/local/bin sh

export UV_PYTHON_INSTALL_DIR=/opt/uv-python
echo 'export UV_PYTHON_INSTALL_DIR=/opt/uv-python' >> /root/.bashrc

useradd --system --user-group --no-create-home --shell /usr/sbin/nologin api

git clone https://github.com/farenus/farenus-api.git /opt/api
cd /opt/api
git checkout vX.Y.Z

install -d -o api -g api -m 750 data
uv sync --locked --no-dev --managed-python --compile-bytecode

install -o root -g api -m 640 .env.example .env
nano .env

cp deploy/farenus-api.service /etc/systemd/system/
nano /etc/systemd/system/farenus-api.service   # zmień PROXY_IP
systemctl daemon-reload
systemctl enable --now farenus-api
```

### Aktualizacja

```bash
cd /opt/api
git fetch --tags
git checkout vX.Y.Z

uv sync --locked --no-dev --managed-python --compile-bytecode

systemctl restart farenus-api
```

Jeśli zmienił się plik `deploy/farenus-api.service`, przed restartem skopiuj go ponownie, zmień `PROXY_IP` i wykonaj `systemctl daemon-reload`.

### Diagnostyka

```bash
systemctl status farenus-api   # stan usługi
journalctl -u farenus-api -f   # logi na żywo
```
