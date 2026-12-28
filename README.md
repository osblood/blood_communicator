# blood_communicator

Messages, contacts, groups, calendar, notes and todos: the service `hero_communicator`, written in Blood.
It has the same contract as the Rust one, so a caller cannot tell them apart where a method is written.

**It is at its beginning, and no Hero uses it.**

| | Methods |
|---|---|
| in the contract | 674, in 11 domains |
| the stored rows (`_get`, `_set`, `_delete`, `_list`, `_find`, `_page`): made from the schemas | 467 |
| to be written by hand | 207, of which `system_ping` is |

A method that is not written answers `... is not written yet`, code -32601.

## Who gets in

Only this Hero itself and its admins. The Rust service has rules in each domain about who sees which row; those
are not written here yet, and these are the messages of people. So `may_call` in `server/main.blood` refuses
everybody else, for all but `system_ping` and `system_whoami`. Take a domain out of it only with its own rules in place.

## Work on it

```bash
make build      # writes server/gen from the schemas, then compiles
make check      # types, format of gen/, unit tests
make run        # installs it and starts it under hero_proc
make contract   # takes the contract again from ../hero_communicator; commit that by itself
```

| Folder | What |
|---|---|
| `services/hero_communicator/` | the contract, copied from `hero_communicator`: change it there |
| `server/<domain>_live.blood` | the methods, by hand |
| `server/<domain>_rules.blood` | what a row must obey, by hand |
| `server/gen/` | made by `make gen`, not in Git |

The data is in `~/hero/var/blood_communicator/`. It never opens the data of the Rust service.
