# The live test

`make test-integration` runs `target/hcommunicator` under hero_proc as `test_blood_communicator`, with data of its
own, and takes all of it away after it.

- **As the owner** it calls with JSON through hero_router.
- **As another Hero** it calls `rpc_bin.sock`, with a session that hero_router opened for the key of that Hero.

It tries every method that is not of `guest` as another Hero, and all of them must be refused.

Two whole Heroes in containers, with all features: [e2e](e2e/README.md).
