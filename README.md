Start the compose:

```
docker compose up -d --build
```

Test the py bindings:

```
docker compose exec py-bindings python /opt/bindings_test.py
```

Test the htc install:

```
docker compose exec htc-binaries sh /opt/cli_test.sh
```
