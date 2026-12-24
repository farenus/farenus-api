import argparse
import hashlib
import secrets

from farenus_api import database
from farenus_api import repositories

parser = argparse.ArgumentParser()
parser.add_argument("name")
parser.add_argument("scopes", nargs="+")
args = parser.parse_args()

secret = secrets.token_hex(32)
secret_hash = hashlib.sha256(secret.encode()).hexdigest()

database.init()
with database.engine.begin() as con:
    key_id = repositories.auth.create_key(
        con=con,
        name=args.name,
        key_hash=secret_hash,
    )
    repositories.auth.add_scopes(
        con=con,
        key_id=key_id,
        scopes=args.scopes,
    )

print("api key created successfully\n")
print(f"name:    {args.name}")
print(f"id:      {key_id}")
print(f"scopes:  {args.scopes}")
print(f"\napi key: {secret}")
