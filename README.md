# Server Health Check CLI

> Just a casual side project I made during a quiet moment at work, purely
> for learning. Not production software — just me practicing Python by
> building something small and fun.

A small Python command-line program that simulates checking the health of a
few servers. Built as a coding assignment to practice core Python patterns:
dictionaries, `random`, `while True` menus, case-insensitive input,
`if`/`elif`/`else` logic, functions (`def`), file logging with
`with open(...)`, and timestamps with `datetime`.

## How it works

1. **Login** — the program asks for a username and password first
   (password input is hidden with `getpass`). Default credentials:
   `admin` / `admin`.
2. **Server dictionary** — three servers are stored in a dictionary, each
   with a randomly assigned status (`online`, `offline`, or `maintance`):

   ```python
   service_in = {
       "web-prod-01": random.choice(log_stat),
       "db-main": random.choice(log_stat),
       "cache-redis": random.choice(log_stat),
   }
   ```

3. **Traffic simulation** — every check generates a random CPU usage
   number from 1 to 100 with `random.randint(1, 100)`.
4. **Case-insensitive input** — whatever the admin types is normalised
   with `.strip().lower()`, so `WEB-PROD-01`, `Web-Prod-01`, and
   `web-prod-01` all work. Type `exit` or `close` to quit.
5. **Alert logic**

   | CPU usage | Status   |
   |-----------|----------|
   | >= 80%    | CRITICAL |
   | 50–79%    | WARNING  |
   | < 50%     | NORMAL   |

6. **Critical logging** — when a server hits CRITICAL, the event is
   appended to a timestamped file under `critical_save/`, e.g.
   `critical_save/CRITICAL2026-12-14_14-41-00.md`, with a line like:

   ```text
   2026-12-14_14-41-00 web-prod-01 92%
   ```

## Run it

```bash
python3 main.py
```

> Note: the `critical_save/` folder must exist before a CRITICAL event is
> logged, otherwise writing the log file will fail.

## Concepts practiced

- `dict` as a simple in-memory data store
- `random.choice` / `random.randint` for simulation
- `while True` menu loop with case-insensitive commands
- Splitting logic into functions (`userlog()`, `dictionary()`)
- ANSI colour codes for terminal output
- `datetime.now()` + `strftime` for timestamps
- Append-mode file writing with `with open(...)`
