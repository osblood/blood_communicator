# Tested Between Real Heroes

Four complete Heroes run inside isolated containers managed through `hero_system_sal`: **Ann**, **Bob**, **Cas**, and **Kee** (an always-on keeper Hero). Each container runs its own `hero_proc`, `hero_router`, and `hcommunicator`, communicating over real Mycelium links between routers. **Their virtual network has no route outside the test harness**, so they never contact any real Hero.

By default the suite tests the binaries currently installed on the host; setting `build` in `inputs.toml` lets you target a specific build.

```bash
lab test --hflow --scenario groups_boxes        # runs in ~80 seconds
```

## Scenarios Covered

| Flow | What it proves |
|---|---|
| `1_image`, `2_boxes`, `3_contacts` | Boots all four Heroes and establishes initial contacts (Bob and Cas do not know each other yet) |
| `4_group` | Adding a member delivers `group_hello` automatically and opens both routers for `guest` only |
| `5_administrators` | A second administrator modifies the group; the keeper receives every entry and is refused when attempting to write |
| `6_newcomer` | A newly added member receives the complete prior transcript; two strangers' routers open automatically for each other |
| `7_writer_off` | Messages still converge on remaining members even after the original writer is shut down |
| `8_all_apart` | All members post concurrently while network cables are severed, then converge identically once reconnected |
| `9_all_at_once` | Three Heroes write 400 messages each at full speed (exposed the concurrency race fixed in Chapter 7) |
| `10_power_cuts` | Kills every process on one Hero mid-write, then kills all four Heroes simultaneously and verifies recovery |
| `11_taken_out` | Removed members learn they were removed and receive no subsequent messages |

**First-time host setup.** Run `hflow_tests/engine_setup.hflow` once to install rootless Podman for your user account without host-wide privileges.

**Known boundaries.** This suite does not yet test two separate physical machines or an actual hardware power cut (killing processes still preserves dirty OS page-cache writes that a sudden power loss would drop).

!!flows path:../../hflow_tests/groups_boxes name:'Integration Test Flows'
