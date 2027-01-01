# blood_communicator: a contract of its own, and four programs with a window beside the server
# The names of the programs are those of skill blood_apps. The service keeps the name blood_communicator: other Heroes, the
# rights, blood_planner and the folder of the data know it by that.
NAME     = hcommunicator
CONTRACT = blood_communicator
WINDOWS  = hmail hchat hcal hcontacts

# A group of twelve Heroes in memory takes its time in the build for tests, on a machine that does more.
export BLOOD_TEST_TIMEOUT_MS = 120000

UI_HOME ?= $(HOME)/.local/blood-ui
.PHONY: client windows install-windows test-windows test-ui-harness ui-qa test-two-heroes test-e2e

# The windows know the contract as a client: client/gen comes from server/gen.
gen-check lint test build release windows: client
client: gen
	@scripts/client.sh

.PHONY: clients
clients: ## The calls that we make to the secrets of hero_router, from its schemas (only when these changed)
	@python3 ../blood_lib/scripts/calls.py server/clients/secrets.blood comm.router_secrets hero_router/services/hero_router/oschemas hero_router secrets:secret_exists,secret_get_by_key,secret_set,secret_delete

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

# On Linux a window is built in a copy of the sources, on a Mac here.
WINDOW_TREE = $$([ "$$(uname)" = Darwin ] && echo . || echo target/window-$$(sed -n 's/.*toolchain: "\([^"]*\)".*/\1/p' workspace.blood))

test-ui-harness: ## Run hostless UI harness & effect tests across ui/link, hmail, hchat, hcal, hcontacts
	@../blood_lib/scripts/build_window.py mail_app.main target/hmail
	@cd $(WINDOW_TREE) && BLOOD_CC="$(BLOOD_CC)" $(BLOOD) test --guard -k "mail_app." -k "link." -k "CommIo" -k "snack stays" -k "times are short" -k "a quote is what" -k "the bar at the bottom"
	@../blood_lib/scripts/build_window.py chat_app.main target/hchat
	@cd $(WINDOW_TREE) && BLOOD_CC="$(BLOOD_CC)" $(BLOOD) test --guard -k "chat_app." -k "CommIo"
	@../blood_lib/scripts/build_window.py calendar_app.main target/hcal
	@cd $(WINDOW_TREE) && BLOOD_CC="$(BLOOD_CC)" $(BLOOD) test --guard -k "calendar_app." -k "CommIo"
	@../blood_lib/scripts/build_window.py contacts_app.main target/hcontacts
	@cd $(WINDOW_TREE) && BLOOD_CC="$(BLOOD_CC)" $(BLOOD) test --guard -k "contacts_app." -k "CommIo"

ui-qa: windows ## Capture light and dark Communicator QA PNGs and loading strips and validate each PNG
	@mkdir -p target/snaps
	@for s in chat_empty chat_loading chat_populated chat_error; do \
	  $(wildcard $(UI_HOME)/bin/ui-run) target/hchat --list-scenes | grep -qx "$$s" || { echo "Missing hchat scene: $$s" >&2; exit 1; }; \
	  for th in light dark; do $(wildcard $(UI_HOME)/bin/ui-run) target/hchat --scene $$s --theme $$th --size 1160x820 --motion instant --snap target/snaps/$${s}_$${th}.png || exit 1; done; \
	done
	@$(wildcard $(UI_HOME)/bin/ui-run) target/hchat --scene chat_loading --theme dark --size 1160x820 --frames 24 --strip target/snaps/chat_loading_dark_strip.png
	@for s in mail_empty mail_loading mail_populated mail_error mail_thread; do \
	  $(wildcard $(UI_HOME)/bin/ui-run) target/hmail --list-scenes | grep -qx "$$s" || { echo "Missing hmail scene: $$s" >&2; exit 1; }; \
	  for th in light dark; do $(wildcard $(UI_HOME)/bin/ui-run) target/hmail --scene $$s --theme $$th --size 1280x820 --motion instant --snap target/snaps/$${s}_$${th}.png || exit 1; done; \
	done
	@$(wildcard $(UI_HOME)/bin/ui-run) target/hmail --scene mail_loading --theme dark --size 1280x820 --frames 24 --strip target/snaps/mail_loading_dark_strip.png
	@for s in cal_empty cal_loading cal_populated cal_error cal_month; do \
	  $(wildcard $(UI_HOME)/bin/ui-run) target/hcal --list-scenes | grep -qx "$$s" || { echo "Missing hcal scene: $$s" >&2; exit 1; }; \
	  for th in light dark; do $(wildcard $(UI_HOME)/bin/ui-run) target/hcal --scene $$s --theme $$th --size 1360x860 --motion instant --snap target/snaps/$${s}_$${th}.png || exit 1; done; \
	done
	@$(wildcard $(UI_HOME)/bin/ui-run) target/hcal --scene cal_loading --theme dark --size 1360x860 --frames 24 --strip target/snaps/cal_loading_dark_strip.png
	@for s in contacts_empty contacts_loading contacts_populated contacts_error contacts_detail; do \
	  $(wildcard $(UI_HOME)/bin/ui-run) target/hcontacts --list-scenes | grep -qx "$$s" || { echo "Missing hcontacts scene: $$s" >&2; exit 1; }; \
	  for th in light dark; do $(wildcard $(UI_HOME)/bin/ui-run) target/hcontacts --scene $$s --theme $$th --size 1240x820 --motion instant --snap target/snaps/$${s}_$${th}.png || exit 1; done; \
	done
	@$(wildcard $(UI_HOME)/bin/ui-run) target/hcontacts --scene contacts_loading --theme dark --size 1240x820 --frames 24 --strip target/snaps/contacts_loading_dark_strip.png
	@python3 -c 'import pathlib, struct; files = [f"target/snaps/{s}_{t}.png" for s in ("chat_empty","chat_loading","chat_populated","chat_error","mail_empty","mail_loading","mail_populated","mail_error","mail_thread","cal_empty","cal_loading","cal_populated","cal_error","cal_month","contacts_empty","contacts_loading","contacts_populated","contacts_error","contacts_detail") for t in ("light","dark")] + ["target/snaps/chat_loading_dark_strip.png","target/snaps/mail_loading_dark_strip.png","target/snaps/cal_loading_dark_strip.png","target/snaps/contacts_loading_dark_strip.png"]; bad = [f for f in files if not pathlib.Path(f).read_bytes().startswith(b"\x89PNG\r\n\x1a\n") or len(pathlib.Path(f).read_bytes()) <= 2048 or struct.unpack(">II", pathlib.Path(f).read_bytes()[16:24])[0] < 1160]; assert not bad, f"invalid pngs: {bad}"; print(f"OK: verified {len(files)} PNG captures in target/snaps/")'

target/as_hero: ui_test/as_hero/main.blood client
	@$(BLOOD) build as_hero.main -o $@

test-windows: windows target/as_hero ## hcal, hcontacts and hchat are used, against the service that runs here (PICTURES=folder)
	@ui_test/test_hcal.py $(PICTURES) & a=$$!; ui_test/test_hchat.py $(PICTURES) & c=$$!; ui_test/test_hcontacts.py $(PICTURES); b=$$?; wait $$a && wait $$c && exit $$b
	@ui_test/test_links.py $(PICTURES)
	@ui_test/test_others.py $(PICTURES)
	@ui_test/test_happ.py $(PICTURES)

test-two-heroes: windows ## Two people on two Heroes use hmail and hchat: this account, and root of this machine
	@ui_test/two_heroes.py $(PICTURES)

test-e2e: ## Two whole Heroes in containers, all features (once before: integration_test/e2e/setup_root.sh)
	@lab test --hflow --scenario two_heroes
