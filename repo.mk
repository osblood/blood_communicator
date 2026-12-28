# blood_communicator: a contract of its own, and two programs with a window beside the server
NAME     = blood_communicator
WINDOWS  = blood_mail blood_chat

.PHONY: client windows install-windows test-windows

# The windows know the contract as a client: client/gen comes from server/gen.
gen-check lint test build release windows: client
client: gen
	@scripts/client.sh

##@ Windows
windows: ## Build blood_mail and blood_chat (once before: make setup in ../blood_lib)
	@for w in mail chat; do ../blood_lib/scripts/build_window.py $${w}_app.main target/blood_$$w || exit 1; done

install-windows: windows ## Build them and put them in ~/hero/bin
	@for w in $(WINDOWS); do install -D target/$$w $(BIN)/$$w; done

test-windows: ## Two people on two Heroes use them: this account, and root of this machine
	@ui_test/two_heroes.py $(PICTURES)
