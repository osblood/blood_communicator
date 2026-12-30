# Two whole Heroes talk to each other

Ann and Bob, each in a container with its own hero_proc, hero_router, blood_lab and communicator. The `hero_system_sal` of **root** makes them, and hero_reflex drives them with typed calls through our router.

```
integration_test/e2e/setup_root.sh      # once on a machine, needs sudo
make test-e2e                           # or: lab test --hflow --scenario two_heroes
```

`setup_root.sh` gives our router the location `root` and makes us an administrator there. A router has one name: when root is known under another one, the script says so and changes nothing.

| Flow | Shows |
|---|---|
| `1_root` | our router reaches `root`, as administrator |
| `2_image` | the image `test_hero_e2e:1` is there; if not, it is made |
| `3_boxes` | two Heroes start, and our router knows them as `test_e2e_ann` and `test_e2e_bob` |
| `4_contacts` | Ann asks, Bob accepts, both read the card of the other |
| `5_chat` | write, delivered, read, answer, change, search, delete |
| `6_group` | a group: both write, both have all, another title, Bob leaves |
| `7_mail` | a mail, an answer in the thread, one taken back, label, star, archive, search |
| `8_calendar` | invite, accept, move, take off |
| `9_sharing` | nothing without a right; read, busy times, book, cancel, shared cards |
| `10_bob_off` | blood_lab stops the communicator of Bob; what Ann wrote comes when it runs again |
| `11_doors` | the router lets Ann into `guest` only; who is blocked gets nothing across |
| `90_teardown` | the boxes go, and their names on our router. The image stays |

## Good to know

- **The programs are those installed here**, not those in `target/`: first `make install`. `3_boxes` copies them to `/root/hero/var/test_communicator_e2e/bin`, because the system SAL of root takes files from its own folders only.
- **The boxes are on the real mycelium**, or our router could not reach them. Their routers let in nobody but us, and each other for `guest`.
- **hero_reflex must be able to call another Hero.** One from before 30 December 2026 says `binary socket missing` or `name the services to call on the other Hero`.
- To look at the boxes after a run, start the flows by hand in hero_reflex and leave out `90_teardown`. `3_boxes` takes away what is left of an earlier run.
- Without root, without the real network, and with power cuts: `hflow_tests/groups_boxes`.
