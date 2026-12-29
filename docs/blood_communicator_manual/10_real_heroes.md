# Tested Between Real Heroes

Four whole Heroes in containers, made through `hero_system_sal`: Ann, Bob, Cas, and Kee, who only keeps copies. Each has its own hero_proc, hero_router and communicator, and they talk over the real mycelium of their routers. **Their network has no way out**, so they never meet a real Hero.

They run the programs that are installed on this machine. `build` in `inputs.toml` takes another build of the communicator.

```
lab test --hflow --scenario groups_boxes        # about 80 seconds
```

| Flow | Shows |
|---|---|
| `1_image`, `2_boxes`, `3_contacts` | the boxes, and who knows whom. Bob and Cas do not know each other |
| `4_group` | who is added hears it by themselves; both routers open, for `guest` only |
| `5_administrators` | a second administrator changes the group; a keeper gets all, and cannot write |
| `6_newcomer` | somebody new sees all from before; the routers of two strangers open for each other |
| `7_writer_off` | a message arrives while its writer is off |
| `8_all_apart` | everybody writes without a network, and has the same after it |
| `9_all_at_once` | three write 400 messages each, as fast as they can. It found the worst fault so far |
| `10_power_cuts` | all programs of one Hero are killed while it writes, then those of all four |
| `11_taken_out` | who is taken out hears it, and gets nothing new |

**The first time on a machine** it needs a container engine: run `hflow_tests/engine_setup.hflow` once. It installs Podman for this account only, without rights on the rest of the machine.

**What it does not show:** two machines, and a real power cut. Killing every program leaves what Linux still had in memory for the disk; a machine that loses its power does not.

Shell inside a box is used on purpose. To call these Heroes with typed steps, the real router would have to know them, and they would hang on the real network.

## The Flows

!!flows path:../../hflow_tests/groups_boxes name:'10 The flows'
