# blood_communicator: a contract of its own, and four programs with a window beside the server
# The names of the programs are those of skill blood_apps. The service keeps the name blood_communicator: other Heroes, the
# rights, blood_planner and the folder of the data know it by that.
NAME     = hcommunicator
CONTRACT = blood_communicator
WINDOWS  = hmail hchat hcal hcontacts

# A group of twelve Heroes in memory takes its time in the build for tests, on a machine that does more.
export BLOOD_TEST_TIMEOUT_MS = 120000

.PHONY: client windows install-windows test-windows test-two-heroes test-e2e

# The windows know the contract as a client: client/gen comes from server/gen.
gen-check lint test build release windows: client
client: gen
	@scripts/client.sh

##@ Windows
windows: ## Build hmail, hchat, hcal and hcontacts (on Linux once before: make setup in ../blood_lib)
	@../blood_lib/scripts/build_window.py mail_app.main target/hmail
	@../blood_lib/scripts/build_window.py chat_app.main target/hchat
	@../blood_lib/scripts/build_window.py calendar_app.main target/hcal
	@../blood_lib/scripts/build_window.py contacts_app.main target/hcontacts

install-windows: windows ## Build them and put them in ~/hero/bin
	@for w in $(WINDOWS); do mkdir -p $(BIN) && cp target/$$w $(BIN)/$$w.new && mv -f $(BIN)/$$w.new $(BIN)/$$w || exit 1; done

# `make install` is the server and the windows.
install: install-windows

test-windows: windows ## hcal, hcontacts and hchat are used, against the service that runs here (PICTURES=folder)
	@ui_test/test_hcal.py $(PICTURES) & a=$$!; ui_test/test_hchat.py $(PICTURES) & c=$$!; ui_test/test_hcontacts.py $(PICTURES); b=$$?; wait $$a && wait $$c && exit $$b

test-two-heroes: windows ## Two people on two Heroes use hmail and hchat: this account, and root of this machine
	@ui_test/two_heroes.py $(PICTURES)

test-e2e: ## Two whole Heroes in containers, all features (once before: integration_test/e2e/setup_root.sh)
	@lab test --hflow --scenario two_heroes
