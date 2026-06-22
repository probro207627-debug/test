import secrets
import base64


def generate_fake_config(server, username: str) -> str:
    """
    Генерирует учебный WireGuard-подобный конфиг.
    Ключи — случайные, НЕ являются настоящими криптографическими парами,
    и предназначены только для демонстрации интерфейса личного кабинета.
    Когда появится реальный VPN-бэкенд, эту функцию нужно заменить
    вызовом настоящего API генерации ключей/сертификатов.
    """
    fake_private_key = base64.b64encode(secrets.token_bytes(32)).decode()
    fake_public_key = base64.b64encode(secrets.token_bytes(32)).decode()
    server_ip = server.ip_address if server else '0.0.0.0'

    config = f"""# ZenBoost VPN — демо-конфигурация для {username}
# Сервер: {server.country if server else 'не выбран'} ({server_ip})
# Этот файл — заглушка интерфейса. Реальные ключи будут выдаваться
# после подключения VPN-бэкенда (WireGuard/OpenVPN сервера).

[Interface]
PrivateKey = {fake_private_key}
Address = 10.66.66.{secrets.randbelow(250) + 2}/32
DNS = 1.1.1.1

[Peer]
PublicKey = {fake_public_key}
Endpoint = {server_ip}:51820
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 25
"""
    return config
