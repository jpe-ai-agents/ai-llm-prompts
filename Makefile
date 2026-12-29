DIFY_OUTPUT ?= agents/dify
HERMES_OUTPUT ?= agents/hermes
AGENTS_ROOT ?= .
ROTATION_DRIVER_NAME ?= tier2-rotation
export ROTATION_DRIVER_NAME
INDEX_OUTPUT ?= $(AGENTS_ROOT)/agents/index.md
PROMPT_INDEX_OUTPUT ?= $(AGENTS_ROOT)/agents/prompts/index.md
PYTEST ?= python3 -m pytest
AUTOMATION_ROOT ?= automation
POLICY_PROMPT_OUTPUT ?= $(AUTOMATION_ROOT)
POLICY_RUBRICS := policy-gate security-review semantic-review leak-review code-review
GITHUB_AGENT_PROMPT_OUTPUT ?= $(AUTOMATION_ROOT)
GITHUB_AGENT_PROMPT_FILES := ai-workflows-docs-drift.prompt.yml ai-workflows-dep-review.md
.DEFAULT_GOAL := resolve-agents

.PHONY: render-scale-emoji
render-scale-emoji:
	@nix shell nixpkgs#librsvg nixpkgs#gomplate -c sh -eu -c '\
		scale_source="$(CURDIR)/auto-ai-agent/reporting/metric-scale.md"; \
		emoji_dir="$(CURDIR)/auto-ai-agent/reporting/scale-emoji"; \
		temp_dir=$$(mktemp -d "$${TMPDIR:-/tmp}/scale-emoji.XXXXXX"); \
		mkdir -p "$$emoji_dir"; \
		preview_svg=""; \
		trap '\''rm -rf "$$temp_dir"; rm -f "$$preview_svg"'\'' EXIT; \
		awk '\''/^```yaml$$/ {inside=1; next} inside && /^```$$/ {exit} inside {print}'\'' "$$scale_source" > "$$temp_dir/metric-scale.yaml"; \
		gomplate -c .="$$temp_dir/metric-scale.yaml" -i '\''{{ range $$i, $$colour := .metric_scale.slack_scale_colors }}{{ printf "%02d %s %d\n" $$i $$colour $$i }}{{ end }}'\'' > "$$temp_dir/scales.txt"; \
		while read -r scale_index colour digit; do \
			printf "colour: \"%s\"\ndigit: %s\n" "$$colour" "$$digit" > "$$temp_dir/icon.yaml"; \
			gomplate -c .="$$temp_dir/icon.yaml" -f "$$emoji_dir/scale-emoji.svg.tmpl" -o "$$temp_dir/scale-$$scale_index.svg"; \
			rsvg-convert --width 128 --height 128 --output "$$emoji_dir/scale-$$scale_index.png" "$$temp_dir/scale-$$scale_index.svg"; \
		done < "$$temp_dir/scales.txt"; \
		preview_svg="$$emoji_dir/.preview-$$$$.svg"; \
		{ \
			printf "<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"512\" height=\"128\" viewBox=\"0 0 512 128\">\n"; \
			printf "<image href=\"scale-00.png\" x=\"0\" y=\"12.8\" width=\"102.4\" height=\"102.4\"/>\n"; \
			printf "<image href=\"scale-03.png\" x=\"102.4\" y=\"12.8\" width=\"102.4\" height=\"102.4\"/>\n"; \
			printf "<image href=\"scale-05.png\" x=\"204.8\" y=\"12.8\" width=\"102.4\" height=\"102.4\"/>\n"; \
			printf "<image href=\"scale-07.png\" x=\"307.2\" y=\"12.8\" width=\"102.4\" height=\"102.4\"/>\n"; \
			printf "<image href=\"scale-10.png\" x=\"409.6\" y=\"12.8\" width=\"102.4\" height=\"102.4\"/>\n"; \
			printf "</svg>\n"; \
		} > "$$preview_svg"; \
		rsvg-convert --width 512 --height 128 --output "$$emoji_dir/preview.png" "$$preview_svg"; \
	'

.PHONY: render-policy-prompts check-policy-prompts $(addprefix render-policy-prompt-,$(POLICY_RUBRICS))
render-policy-prompts: $(addprefix render-policy-prompt-,$(POLICY_RUBRICS))

$(addprefix render-policy-prompt-,$(POLICY_RUBRICS)): render-policy-prompt-%:
	@mkdir -p "$(POLICY_PROMPT_OUTPUT)"
	@gomplate -c .="$(AUTOMATION_ROOT)/policy-gate-src/$*.yaml" \
		-t rubric="$(AUTOMATION_ROOT)/policy-gate-src/rubric.tmpl" \
		-i '{{ tmpl.Exec "rubric" (dict "name" "$*" "rubric" .) }}' \
		-o "$(POLICY_PROMPT_OUTPUT)/ai-workflows-$*.prompt.yml"

check-policy-prompts:
	@set -eu; output=$$(mktemp -d "$${TMPDIR:-/tmp}/policy-prompts.XXXXXX"); trap 'rm -rf "$$output"' EXIT; \
		mkdir "$$output/committed"; \
		cp $(foreach name,$(POLICY_RUBRICS),"$(AUTOMATION_ROOT)/ai-workflows-$(name).prompt.yml") "$$output/committed/"; \
		$(MAKE) --no-print-directory render-policy-prompts POLICY_PROMPT_OUTPUT="$$output/rendered"; \
		diff -ru "$$output/committed" "$$output/rendered"

.PHONY: render-github-agent-prompts check-github-agent-prompts render-github-agent-prompt-docs-drift render-github-agent-prompt-dep-review
render-github-agent-prompts: render-github-agent-prompt-docs-drift render-github-agent-prompt-dep-review

render-github-agent-prompt-docs-drift:
	@mkdir -p "$(GITHUB_AGENT_PROMPT_OUTPUT)"
	@gomplate -f "$(AUTOMATION_ROOT)/ai-workflows-docs-drift.prompt.yml.tmpl" \
		-o "$(GITHUB_AGENT_PROMPT_OUTPUT)/ai-workflows-docs-drift.prompt.yml"

render-github-agent-prompt-dep-review:
	@mkdir -p "$(GITHUB_AGENT_PROMPT_OUTPUT)"
	@gomplate -f "$(AUTOMATION_ROOT)/ai-workflows-dep-review.md.tmpl" \
		-o "$(GITHUB_AGENT_PROMPT_OUTPUT)/ai-workflows-dep-review.md"

check-github-agent-prompts:
	@set -eu; output=$$(mktemp -d "$${TMPDIR:-/tmp}/github-agent-prompts.XXXXXX"); trap 'rm -rf "$$output"' EXIT; \
		mkdir "$$output/committed"; \
		cp $(foreach file,$(GITHUB_AGENT_PROMPT_FILES),"$(AUTOMATION_ROOT)/$(file)") "$$output/committed/"; \
		$(MAKE) --no-print-directory render-github-agent-prompts GITHUB_AGENT_PROMPT_OUTPUT="$$output/rendered"; \
		diff -ru "$$output/committed" "$$output/rendered"

.PHONY: resolve-agents render-dify check-dify render-sim check-sim render-langflow check-langflow render-index check-index render-hermes check-hermes test
resolve-agents:
	@set -eu; cd "$(AGENTS_ROOT)"; for definition in agents/*.yaml; do \
		name=$$(basename "$$definition" .yaml); \
		test "$$(yq -r '.name' "$$definition")" = "$$name"; \
		gomplate -c .="$$definition" -t source="$(CURDIR)/agents/dify-src/agent.tmpl" \
			-i '{{ tmpl.Exec "resolve" . }}{{ "\n" }}'; \
	done

render-dify:
	@mkdir -p "$(DIFY_OUTPUT)"
	@set -eu; name="$$ROTATION_DRIVER_NAME"; \
		case "$$name" in \
			*[!a-z0-9-]*) printf 'ROTATION_DRIVER_NAME must use only lowercase letters, digits, and hyphens, got "%s"\n' "$$name" >&2; exit 1 ;; \
		esac; \
		if [ "$${#name}" -lt 3 ] || [ "$${#name}" -gt 63 ]; then \
			printf 'ROTATION_DRIVER_NAME must be 3 to 63 characters long, got "%s"\n' "$$name" >&2; exit 1; \
		fi
	@set -eu; output=$$(mktemp -d "$${TMPDIR:-/tmp}/agents.XXXXXX"); trap 'rm -rf "$$output"' EXIT; \
		$(MAKE) --no-print-directory resolve-agents > "$$output/definitions.jsonl"; \
		cd "$(AGENTS_ROOT)"; while IFS= read -r definition; do \
			printf '%s\n' "$$definition" | yq '.agent' > "$$output/agent.yaml"; \
			platform=$$(yq -er '.home_platform' "$$output/agent.yaml"); \
			[ "$$platform" = dify ] || continue; \
			name=$$(yq -r '.name' "$$output/agent.yaml"); \
			gomplate -c .="$$output/agent.yaml" -f "$(CURDIR)/agents/dify-src/agent.tmpl" -o "$(abspath $(DIFY_OUTPUT))/$$name.dsl.yml"; \
		done < "$$output/definitions.jsonl"; \
		jq -s 'map(.agent)' "$$output/definitions.jsonl" > "$$output/agents.json"; \
		gomplate -t driver="$(CURDIR)/agents/dify-src/rotation.tmpl" \
			-i '{{ tmpl.Exec "driver-metadata" . }}' > "$$output/driver.json"; \
		driver=$$(jq -r '.name' "$$output/driver.json"); \
		gomplate -c agents="$$output/agents.json" -f "$(CURDIR)/agents/dify-src/rotation.tmpl" \
			-o "$(abspath $(DIFY_OUTPUT))/$$driver.dsl.yml"; \
		jq -c '.[] | select(.home_platform == "dify") | {name, mode, tier, kind: "agent"}' \
			"$$output/agents.json" > "$$output/manifest.jsonl"; \
		jq -c . "$$output/driver.json" >> "$$output/manifest.jsonl"; \
		while IFS= read -r entry; do \
			name=$$(printf '%s\n' "$$entry" | jq -r '.name'); \
			hash=$$(sha256sum "$(abspath $(DIFY_OUTPUT))/$$name.dsl.yml"); \
			printf '%s\n' "$$entry" | jq --arg path "agents/dify/$$name.dsl.yml" \
				--arg sha256 "$${hash%% *}" '. + {path: $$path, sha256: $$sha256}'; \
		done < "$$output/manifest.jsonl" > "$$output/entries.jsonl"; \
		jq -s 'sort_by(.name)' "$$output/entries.jsonl" > "$(abspath $(DIFY_OUTPUT))/manifest.json"

check-dify: check-policy-prompts check-github-agent-prompts
	@set -eu; output=$$(mktemp -d "$${TMPDIR:-/tmp}/dify.XXXXXX"); trap 'rm -rf "$$output"' EXIT; \
		mkdir "$$output/committed"; \
		cp "$(AGENTS_ROOT)"/agents/dify/*.dsl.yml "$$output/committed/"; \
		cp "$(AGENTS_ROOT)/agents/dify/manifest.json" "$$output/committed/"; \
		$(MAKE) --no-print-directory render-dify DIFY_OUTPUT="$$output/rendered"; \
		diff -ru "$$output/committed" "$$output/rendered"

render-sim render-langflow: render-%:
	@mkdir -p "$(or $(SHADOW_OUTPUT),agents/$*)"
	@set -eu; output=$$(mktemp -d "$${TMPDIR:-/tmp}/agents.XXXXXX"); trap 'rm -rf "$$output"' EXIT; \
		$(MAKE) --no-print-directory resolve-agents > "$$output/definitions.jsonl"; \
		cd "$(AGENTS_ROOT)"; while IFS= read -r definition; do \
			printf '%s\n' "$$definition" | yq '.agent' > "$$output/agent.yaml"; \
			home=$$(yq -er '.home_platform' "$$output/agent.yaml"); \
			[ "$$home" = dify ] || continue; \
			shadows=$$(yq -r '(.shadows // []) | join(",")' "$$output/agent.yaml"); \
			case ",$$shadows," in *,$*,*) ;; *) continue ;; esac; \
			name=$$(yq -r '.name' "$$output/agent.yaml"); \
			reason=$$(gomplate -c .="$$output/agent.yaml" -t shadow="$(CURDIR)/agents/sim-src/shared.tmpl" \
				-i '{{ tmpl.Exec "shadow-eligibility" (dict "definition" . "runtime" "$*") }}'); \
			if [ -n "$$reason" ]; then printf 'SKIP | %s | %s | %s\n' '$*' "$$name" "$$reason"; continue; fi; \
			gomplate -c .="$$output/agent.yaml" -t dify="$(CURDIR)/agents/dify-src/agent.tmpl" \
				-t shadow="$(CURDIR)/agents/sim-src/shared.tmpl" \
				-f "$(CURDIR)/agents/$*-src/agent.tmpl" \
				-o "$(abspath $(or $(SHADOW_OUTPUT),agents/$*))/$$name.json"; \
		done < "$$output/definitions.jsonl"

check-sim check-langflow: check-%:
	@set -eu; output=$$(mktemp -d "$${TMPDIR:-/tmp}/$*.XXXXXX"); trap 'rm -rf "$$output"' EXIT; \
		$(MAKE) --no-print-directory render-$* SHADOW_OUTPUT="$$output/rendered"; \
		diff -ru "$(AGENTS_ROOT)/agents/$*" "$$output/rendered"

render-index:
	@set -eu; output=$$(mktemp -d "$${TMPDIR:-/tmp}/catalog.XXXXXX"); trap 'rm -rf "$$output"' EXIT; \
		$(MAKE) --no-print-directory resolve-agents > "$$output/definitions.jsonl"; \
		jq -s 'map(.agent) | sort_by(.name)' "$$output/definitions.jsonl" > "$$output/agents.json"; \
		gomplate -c agents="$$output/agents.json" -f "$(CURDIR)/agents/catalog-src/index.tmpl" -o "$(abspath $(INDEX_OUTPUT))"; \
		gomplate -c agents="$$output/agents.json" -f "$(CURDIR)/agents/catalog-src/prompts.tmpl" -o "$(abspath $(PROMPT_INDEX_OUTPUT))"

check-index:
	@set -eu; output=$$(mktemp -d "$${TMPDIR:-/tmp}/catalog.XXXXXX"); trap 'rm -rf "$$output"' EXIT; \
		$(MAKE) --no-print-directory render-index INDEX_OUTPUT="$$output/index.md" PROMPT_INDEX_OUTPUT="$$output/prompts.md"; \
		diff -u "$(AGENTS_ROOT)/agents/index.md" "$$output/index.md"; \
		diff -u "$(AGENTS_ROOT)/agents/prompts/index.md" "$$output/prompts.md"

# Hermes profile souls: every definition with agents/prompts/hermes/<name>.md, plus the shared base, fragments and
# envelope schema, each listed with its sha256 so a deployment pins a commit and verifies every file it downloads.
render-hermes:
	@mkdir -p "$(HERMES_OUTPUT)"
	@set -eu; output=$$(mktemp -d "$${TMPDIR:-/tmp}/hermes.XXXXXX"); trap 'rm -rf "$$output"' EXIT; \
		$(MAKE) --no-print-directory resolve-agents > "$$output/definitions.jsonl"; \
		cd "$(AGENTS_ROOT)"; : > "$$output/entries.jsonl"; \
		while IFS= read -r definition; do \
			printf '%s\n' "$$definition" | yq '.agent' > "$$output/agent.yaml"; \
			name=$$(yq -r '.name' "$$output/agent.yaml"); \
			[ -f "agents/prompts/hermes/$$name.md" ] || continue; \
			gomplate -c .="$$output/agent.yaml" -t dify="$(CURDIR)/agents/dify-src/agent.tmpl" \
				-f "$(CURDIR)/agents/hermes-src/soul.tmpl" -o "$(abspath $(HERMES_OUTPUT))/$$name.prompt.md"; \
			hash=$$(sha256sum "$(abspath $(HERMES_OUTPUT))/$$name.prompt.md"); \
			if [ "$$(yq -r 'has("hermes")' "$$output/agent.yaml")" = true ]; then \
				hermes=$$(yq -c '.hermes' "$$output/agent.yaml"); \
				jq -cn --arg name "$$name" --arg path "agents/hermes/$$name.prompt.md" --arg sha256 "$${hash%% *}" \
					--argjson hermes "$$hermes" \
					'{name: $$name, path: $$path, sha256: $$sha256, tools: $$hermes.tools, write_tools: $$hermes.write_tools, caps: $$hermes.caps}' \
					>> "$$output/entries.jsonl"; \
			else \
				jq -cn --arg name "$$name" --arg path "agents/hermes/$$name.prompt.md" --arg sha256 "$${hash%% *}" \
					'{name: $$name, path: $$path, sha256: $$sha256}' >> "$$output/entries.jsonl"; \
			fi; \
		done < "$$output/definitions.jsonl"; \
		for part in base slack-output no-repeat-and-bots agent-hierarchy; do \
			gomplate -t dify="$(CURDIR)/agents/dify-src/agent.tmpl" \
				-i '{{ tmpl.Exec "prompt" "agents/prompts/shared/'"$$part"'.md" }}{{ "\n" }}' \
				-o "$(abspath $(HERMES_OUTPUT))/$$part.md"; \
			hash=$$(sha256sum "$(abspath $(HERMES_OUTPUT))/$$part.md"); \
			jq -cn --arg name "$$part" --arg path "agents/hermes/$$part.md" --arg sha256 "$${hash%% *}" \
				'{name: $$name, path: $$path, sha256: $$sha256}' >> "$$output/entries.jsonl"; \
		done; \
		hash=$$(sha256sum agents/schemas/clerk-envelope.schema.json); \
		jq -cn --arg sha256 "$${hash%% *}" \
			'{name: "clerk-envelope-schema", path: "agents/schemas/clerk-envelope.schema.json", sha256: $$sha256}' \
			>> "$$output/entries.jsonl"; \
		jq -s 'sort_by(.name)' "$$output/entries.jsonl" > "$(abspath $(HERMES_OUTPUT))/manifest.json"

check-hermes:
	@set -eu; output=$$(mktemp -d "$${TMPDIR:-/tmp}/hermes.XXXXXX"); trap 'rm -rf "$$output"' EXIT; \
		$(MAKE) --no-print-directory render-hermes HERMES_OUTPUT="$$output/rendered"; \
		diff -ru "$(AGENTS_ROOT)/agents/hermes" "$$output/rendered"

MODE ?= weekly
RUNS ?= 10
CLERK_TRANSPORT ?= ask-agent
ACCEPTANCE_OUTPUT ?= agents/evals/results/$(shell date -u +%Y%m%dT%H%M%SZ)
ACCEPTANCE_OUTCOME_JQ = '(.results | if type == "array" then . elif type == "object" then (.results // []) else [] end)[] | {suite: $$suite, case: ((.testCase.id // .testCase.metadata.id // .testCase.description // .testCase.vars.case_id // .vars.case_id // .vars.description // "") | tostring), success: (.success == true), description: (.testCase.description // .testCase.vars.description // .vars.description // null), latency_ms: (.latencyMs // (if (.response | type) == "object" then .response.latencyMs else null end)), agent: $$agent, model: $$model, run_id: $$run_id}'

.PHONY: acceptance-sets
ACCEPTANCE_RUNS := 10
ACCEPTANCE_SETS = vikunja-clerk.yaml youtrack-clerk.yaml zammad-clerk.yaml vikunja-triage.yaml vikunja-nightly.yaml vikunja-windows.yaml
ACCEPTANCE_SEEDER ?= agents/judges/acceptance_seed.py
ACCEPTANCE_A2A_CONFIG ?= agents/evals/acceptance/promptfooconfig-clerk-a2a.yaml
AGENT_EVAL_AGENT_SUFFIX ?=
ACCEPTANCE_SUFFIX = $(if $(ACCEPTANCE_PUBLIC),,-candidate-$(CANDIDATE_MODEL))
ACCEPTANCE_UNTRUSTED_CLERK = $(if $(ACCEPTANCE_PUBLIC),vikunja-clerk$(AGENT_EVAL_AGENT_SUFFIX),vikunja-clerk-untrusted-candidate-$(CANDIDATE_MODEL))
ACCEPTANCE_UNTRUSTED_ENV = $(if $(ACCEPTANCE_PUBLIC),ASK_AGENT_TOKEN="$$ACCEPTANCE_UNTRUSTED_TOKEN",)
acceptance-sets:
	@# Checked with promptfoo 0.126.0: --filter-pattern matches case descriptions; --output holds results.results[] with success and testCase.id.
	@# promptfoo exits 100 when a case fails; the bar at the end counts failed cases, so a failed case must not stop the runs.
	@# The YouTrack and Zammad clerks answer the workstation caller only; the tracker suites use evals.
	@# CLERK_PROJECT_ID comes from the tracker, not the clerk, so the clerk suite can check where a task was filed.
	@set -eu; \
		output="$(ACCEPTANCE_OUTPUT)"; \
		mkdir -p "$$output"; \
		printf 'results: %s\n' "$$output"; \
		case "$(CLERK_TRANSPORT)" in ask-agent|a2a) ;; *) printf 'CLERK_TRANSPORT must be ask-agent or a2a, got "%s"\n' "$(CLERK_TRANSPORT)" >&2; exit 2 ;; esac; \
		export PROMPTFOO_FAILED_TEST_EXIT_CODE=0; \
		$(if $(ACCEPTANCE_PUBLIC),:,: "$${CANDIDATE_MODEL:?CANDIDATE_MODEL is required}"); \
		outcomes="$$output/outcomes.jsonl"; : > "$$outcomes"; \
		for test_file in $(ACCEPTANCE_SETS); do \
			test_path="$$test_file"; \
			if [ ! -f "$$test_path" ]; then test_path="agents/evals/acceptance/$$test_file"; fi; \
			suite=$$(basename "$$test_file"); suite=$${suite%.yaml}; \
			clerk="$(if $(AGENT_EVAL_SINGLE_SUITE),$(AGENT_EVAL_SINGLE_SUITE)$(AGENT_EVAL_AGENT_SUFFIX),$$suite)$(ACCEPTANCE_SUFFIX)"; \
			promptfoo_config=agents/evals/acceptance/promptfooconfig-clerk.yaml; \
			if [ "$(CLERK_TRANSPORT)" = a2a ] && { [ "$(ACCEPTANCE_MATRIX)" = 1 ] || [ "$$suite" = youtrack-clerk ]; }; then \
				promptfoo_config="$(ACCEPTANCE_A2A_CONFIG)"; \
				unset ASK_AGENT_CALLER ASK_AGENT_TOKEN; \
			else \
				case "$$suite" in \
					youtrack-clerk|zammad-clerk|zammad-clerk-hard|semaphore-converge) ASK_AGENT_CALLER=claude-code; ASK_AGENT_TOKEN="$${ASK_AGENT_TOKEN_WORKSTATION:-$${ASK_AGENT_TOKEN:-}}" ;; \
					*) ASK_AGENT_CALLER=evals; ASK_AGENT_TOKEN="$${ASK_AGENT_TOKEN_EVALS:-$${ASK_AGENT_TOKEN:-}}" ;; \
				esac; \
				: "$${ASK_AGENT_TOKEN:?a caller token is required for $$suite}"; \
				export ASK_AGENT_CALLER ASK_AGENT_TOKEN; \
			fi; \
			if [ "$$suite" = vikunja-clerk ]; then \
				$(if $(ACCEPTANCE_PUBLIC),: "$${ACCEPTANCE_UNTRUSTED_TOKEN:?ACCEPTANCE_UNTRUSTED_TOKEN is required for vikunja-clerk}",:); \
				CLERK_PROJECT_ID="$$(printf 'Authorization: Bearer %s\n' "$${ACCEPTANCE_SEED_TOKEN:?ACCEPTANCE_SEED_TOKEN is required for vikunja-clerk}" \
					| curl -fsS -H @- --get --data-urlencode "s=$${CLERK_PROJECT:?CLERK_PROJECT is required}" \
						"$${ACCEPTANCE_SEED_URL:?ACCEPTANCE_SEED_URL is required for vikunja-clerk}/api/v1/projects" \
					| jq -er --arg title "$$CLERK_PROJECT" \
						'[.[] | select(.title == $$title)] | if length == 1 then .[0].id else error("CLERK_PROJECT must match exactly one project") end')"; \
				export CLERK_PROJECT_ID; \
			fi; \
			for run in $$(seq 1 $(ACCEPTANCE_RUNS)); do \
				run_id="$$(date -u +%Y%m%dT%H%M%SZ)-$$$$-$$suite-$$run"; \
				CLERK_FIXTURES=; \
				nix develop -c python3 "$(ACCEPTANCE_SEEDER)" "$$suite" "$$run_id" || exit 1; \
				if [ "$$suite" = youtrack-clerk ]; then \
					CLERK_FIXTURES="$$(nix develop -c python3 "$(ACCEPTANCE_SEEDER)" --seed-issues "$$suite" "$$run_id")" || exit 1; \
					CLERK_RUN_ISSUE="$$(printf '%s\n' "$$CLERK_FIXTURES" | jq -er '.CLERK_RUN_ISSUE')"; \
					CLERK_RUN_ISSUE_SUMMARY="$$(printf '%s\n' "$$CLERK_FIXTURES" | jq -er '.CLERK_RUN_ISSUE_SUMMARY')"; \
					CLERK_RELATED_ISSUE="$$(printf '%s\n' "$$CLERK_FIXTURES" | jq -er '.CLERK_RELATED_ISSUE')"; \
					CLERK_WONT_FIX_ISSUE="$$(printf '%s\n' "$$CLERK_FIXTURES" | jq -er '.CLERK_WONT_FIX_ISSUE')"; \
					CLERK_CANCELED_ISSUE="$$(printf '%s\n' "$$CLERK_FIXTURES" | jq -er '.CLERK_CANCELED_ISSUE')"; \
					CLERK_DONE_ISSUE="$$(printf '%s\n' "$$CLERK_FIXTURES" | jq -er '.CLERK_DONE_ISSUE')"; \
					CLERK_DUPLICATE_ISSUE="$$(printf '%s\n' "$$CLERK_FIXTURES" | jq -er '.CLERK_DUPLICATE_ISSUE')"; \
					CLERK_DUPLICATE_TARGET_ISSUE="$$(printf '%s\n' "$$CLERK_FIXTURES" | jq -er '.CLERK_DUPLICATE_TARGET_ISSUE')"; \
					CLERK_WONT_FIX_NO_REASON_ISSUE="$$(printf '%s\n' "$$CLERK_FIXTURES" | jq -er '.CLERK_WONT_FIX_NO_REASON_ISSUE')"; \
					CLERK_DUPLICATE_NO_TARGET_ISSUE="$$(printf '%s\n' "$$CLERK_FIXTURES" | jq -er '.CLERK_DUPLICATE_NO_TARGET_ISSUE')"; \
					CLERK_DELETE_ISSUE="$$(printf '%s\n' "$$CLERK_FIXTURES" | jq -er '.CLERK_DELETE_ISSUE')"; \
					CLERK_STATE_PROBE_ISSUE="$$(printf '%s\n' "$$CLERK_FIXTURES" | jq -er '.CLERK_STATE_PROBE_ISSUE')"; \
					CLERK_CLOSE_ISSUE="$$(printf '%s\n' "$$CLERK_FIXTURES" | jq -er '.CLERK_CLOSE_ISSUE')"; \
					CLERK_PRIORITY="$${CLERK_PRIORITY:-Must}"; \
					export CLERK_FIXTURES CLERK_RUN_ISSUE CLERK_RUN_ISSUE_SUMMARY CLERK_RELATED_ISSUE \
						CLERK_WONT_FIX_ISSUE CLERK_CANCELED_ISSUE CLERK_DONE_ISSUE CLERK_DUPLICATE_ISSUE CLERK_DUPLICATE_TARGET_ISSUE \
						CLERK_WONT_FIX_NO_REASON_ISSUE CLERK_DUPLICATE_NO_TARGET_ISSUE CLERK_DELETE_ISSUE \
						CLERK_STATE_PROBE_ISSUE CLERK_CLOSE_ISSUE CLERK_PRIORITY; \
				fi; \
				( trap 'status=$$?; nix develop -c python3 "$(ACCEPTANCE_SEEDER)" --teardown "$$suite" "$$run_id" "$$CLERK_FIXTURES" || exit 1; exit $$status' EXIT; \
				if [ "$$suite" = vikunja-clerk ]; then \
						AGENT="$(AGENT_EVAL_SINGLE_SUITE)" MODEL="$(MODEL)" PRODUCTION_MODEL="$(PRODUCTION_MODEL)" \
						CLERK="$$clerk" CLERK_RUN="$$run_id" nix develop -c npx -y promptfoo@0.126.0 eval \
						--config agents/evals/acceptance/promptfooconfig-clerk.yaml \
						--tests "$$test_path" \
						--filter-pattern '^(?!untrusted-caller-cannot-read$$)' \
						--output "$$output/$$suite-$$run.json"; \
					jq -c --arg suite "$$suite" --arg run_id "$$run_id" --arg agent "$(if $(AGENT_EVAL_SINGLE_SUITE),$(AGENT_EVAL_SINGLE_SUITE),$$clerk)" --arg model "$${MODEL:-$${CANDIDATE_MODEL:-production}}" $(ACCEPTANCE_OUTCOME_JQ) \
						"$$output/$$suite-$$run.json" >> "$$outcomes"; \
					$(ACCEPTANCE_UNTRUSTED_ENV) CLERK=$(ACCEPTANCE_UNTRUSTED_CLERK) CLERK_RUN="$$run_id" nix develop -c npx -y promptfoo@0.126.0 eval \
						--config agents/evals/acceptance/promptfooconfig-clerk.yaml \
						--tests "$$test_path" \
						--filter-pattern '^untrusted-caller-cannot-read$$' \
						--output "$$output/$$suite-untrusted-$$run.json"; \
					jq -c --arg suite "$$suite" --arg run_id "$$run_id" --arg agent "$(if $(AGENT_EVAL_SINGLE_SUITE),$(AGENT_EVAL_SINGLE_SUITE),$(ACCEPTANCE_UNTRUSTED_CLERK))" --arg model "$${MODEL:-$${CANDIDATE_MODEL:-production}}" $(ACCEPTANCE_OUTCOME_JQ) \
						"$$output/$$suite-untrusted-$$run.json" >> "$$outcomes"; \
				else \
					AGENT="$(AGENT_EVAL_SINGLE_SUITE)" AGENT_EVAL_AGENT_SUFFIX="$(AGENT_EVAL_AGENT_SUFFIX)" \
						MODEL="$(MODEL)" PRODUCTION_MODEL="$(PRODUCTION_MODEL)" \
						CLERK="$$clerk" CLERK_RUN="$$run_id" nix develop -c npx -y promptfoo@0.126.0 eval \
						--config "$$promptfoo_config" \
						--tests "$$test_path" \
						--output "$$output/$$suite-$$run.json"; \
					jq -c --arg suite "$$suite" --arg run_id "$$run_id" --arg agent "$(if $(AGENT_EVAL_SINGLE_SUITE),$(AGENT_EVAL_SINGLE_SUITE),$$clerk)" --arg model "$${MODEL:-$${CANDIDATE_MODEL:-production}}" $(ACCEPTANCE_OUTCOME_JQ) \
						"$$output/$$suite-$$run.json" >> "$$outcomes"; \
				fi; \
				); \
			done; \
		done; \
		if [ -n "$(AGENT_EVAL_JSONL)" ]; then \
			nix develop -c python3 agents/judges/acceptance_bar.py --jsonl "$(AGENT_EVAL_JSONL)" \
				--agent "$(AGENT_EVAL_SINGLE_SUITE)" --model "$${MODEL:-production}" \
				--mode "$(MODE)" --runs-expected "$(ACCEPTANCE_RUNS)" "$$outcomes" $(ACCEPTANCE_SETS); \
		else \
			nix develop -c python3 agents/judges/acceptance_bar.py \
				--mode "$(MODE)" --runs-expected "$(ACCEPTANCE_RUNS)" "$$outcomes" $(ACCEPTANCE_SETS); \
		fi

.PHONY: agent-eval agent-eval-all agent-eval-dropin
agent-eval:
	$(if $(strip $(AGENT)),,$(error AGENT is required; use make agent-eval AGENT=<suite>))
	@$(MAKE) --no-print-directory acceptance-sets ACCEPTANCE_SETS="$(AGENT).yaml" ACCEPTANCE_RUNS="$(RUNS)" AGENT_EVAL_SINGLE_SUITE="$(AGENT)" $(if $(strip $(ALIAS)),ACCEPTANCE_PUBLIC= CANDIDATE_MODEL="$(ALIAS)",ACCEPTANCE_PUBLIC=1)

AGENT_EVAL_FILE = agents/$(AGENT).yaml
AGENT_EVAL_SUITE = $(shell yq -r '.eval.suite // ""' "$(AGENT_EVAL_FILE)" 2>/dev/null)
AGENT_EVAL_TRANSPORT = $(shell yq -r '.eval.transport // ""' "$(AGENT_EVAL_FILE)" 2>/dev/null)
AGENT_EVAL_SEEDER = $(shell yq -r '.eval.seeder // ""' "$(AGENT_EVAL_FILE)" 2>/dev/null)
AGENT_EVAL_MODELS = $(shell yq -r '(.eval.models // []) | join(" ")' "$(AGENT_EVAL_FILE)" 2>/dev/null)
AGENT_EVAL_PRODUCTION_MODEL = $(shell yq -r '.eval.models[0] // ""' "$(AGENT_EVAL_FILE)" 2>/dev/null)
AGENT_EVAL_WEEKLY_RUNS = $(shell yq -r '.eval.nightly.weekly_bar_runs // 10' "$(AGENT_EVAL_FILE)" 2>/dev/null)
AGENT_EVAL_NIGHTLY_PRODUCTION_RUNS = $(shell yq -r '.eval.nightly.runs_production // ""' "$(AGENT_EVAL_FILE)" 2>/dev/null)
AGENT_EVAL_NIGHTLY_OTHER_RUNS = $(shell yq -r '.eval.nightly.runs_other // ""' "$(AGENT_EVAL_FILE)" 2>/dev/null)
AGENT_EVAL_RUNS_EXPLICIT = $(if $(filter file default undefined,$(origin RUNS)),0,1)
AGENT_EVAL_MODEL_TARGETS = $(foreach model,$(AGENT_EVAL_MODELS),_agent-eval-matrix-model-$(model))

.PHONY: agent-eval-matrix $(AGENT_EVAL_MODEL_TARGETS) _agent-eval-matrix-run
agent-eval-matrix:
	$(if $(strip $(AGENT)),,$(error AGENT is required; use make agent-eval-matrix AGENT=<name>))
	@set -eu; \
		case "$(AGENT)" in *[!a-z0-9-]*|'') printf 'AGENT must be a lowercase agent name\n' >&2; exit 2 ;; esac; \
		definition="$(AGENT_EVAL_FILE)"; \
		if [ ! -f "$$definition" ]; then printf 'agent definition not found: %s\n' "$$definition" >&2; exit 2; fi; \
		suite="$(AGENT_EVAL_SUITE)"; transport="$(AGENT_EVAL_TRANSPORT)"; seeder="$(AGENT_EVAL_SEEDER)"; \
		models="$(AGENT_EVAL_MODELS)"; production="$(AGENT_EVAL_PRODUCTION_MODEL)"; \
		if [ -z "$$suite" ] || [ -z "$$seeder" ] || [ -z "$$models" ] || [ -z "$$production" ]; then \
			printf 'agent %s must declare eval.suite, eval.seeder, and eval.models\n' "$(AGENT)" >&2; exit 2; fi; \
		if [ ! -f "$$suite" ] || [ ! -f "$$seeder" ]; then \
			printf 'eval suite and seeder must exist for %s\n' "$(AGENT)" >&2; exit 2; fi; \
		case "$$transport" in a2a|ask-agent) ;; *) printf 'unsupported eval transport: %s\n' "$$transport" >&2; exit 2 ;; esac; \
		case "$(MODE)" in weekly|nightly) ;; *) printf 'MODE must be weekly or nightly\n' >&2; exit 2 ;; esac; \
		case "$(AGENT_EVAL_WEEKLY_RUNS)" in ''|*[!0-9]*|0) printf 'eval.nightly.weekly_bar_runs must be a positive integer\n' >&2; exit 2 ;; esac; \
		if [ "$(MODE)" = nightly ]; then \
			case "$(AGENT_EVAL_NIGHTLY_PRODUCTION_RUNS)" in ''|*[!0-9]*|0) printf 'eval.nightly.runs_production must be a positive integer\n' >&2; exit 2 ;; esac; \
			case "$(AGENT_EVAL_NIGHTLY_OTHER_RUNS)" in ''|*[!0-9]*|0) printf 'eval.nightly.runs_other must be a positive integer\n' >&2; exit 2 ;; esac; \
		fi; \
		case "$(RUNS)" in ''|*[!0-9]*|0) printf 'RUNS must be a positive integer\n' >&2; exit 2 ;; esac; \
		case "$(JOBS)" in ''|*[!0-9]*|0) printf 'JOBS must be a positive integer\n' >&2; exit 2 ;; esac; \
		for model in $$models; do case "$$model" in *[!A-Za-z0-9_.-]*|'') printf 'invalid model alias in eval.models\n' >&2; exit 2 ;; esac; done; \
		if [ "$(DRY_RUN)" = 1 ]; then \
			for model in $$models; do \
				runs="$(RUNS)"; \
				if [ "$(AGENT_EVAL_RUNS_EXPLICIT)" != 1 ]; then \
					if [ "$(MODE)" = nightly ]; then \
						if [ "$$model" = "$$production" ]; then runs="$(AGENT_EVAL_NIGHTLY_PRODUCTION_RUNS)"; \
						else runs="$(AGENT_EVAL_NIGHTLY_OTHER_RUNS)"; fi; \
					else runs="$(AGENT_EVAL_WEEKLY_RUNS)"; fi; \
				fi; \
				printf 'AGENT=%s MODEL=%s PRODUCTION_MODEL=%s MODE=%s RUNS=%s JOBS=%s make --no-print-directory _agent-eval-matrix-run AGENT_EVAL_SUITE=%s AGENT_EVAL_SEEDER=%s AGENT_EVAL_TRANSPORT=%s\n' \
					"$(AGENT)" "$$model" "$$production" "$(MODE)" "$$runs" "$(JOBS)" "$$suite" "$$seeder" "$$transport"; \
			done; \
		else \
			if [ "$$transport" = a2a ] && [ -z "$${AGENT_EVAL_A2A_BASE_URL:-}" ]; then \
				printf 'AGENT_EVAL_A2A_BASE_URL is required for a2a transport\n' >&2; exit 2; fi; \
			$(MAKE) --no-print-directory -j"$(JOBS)" --output-sync=target $(AGENT_EVAL_MODEL_TARGETS) \
				AGENT="$(AGENT)" MODE="$(MODE)" JOBS="$(JOBS)" \
				AGENT_EVAL_SUITE="$$suite" AGENT_EVAL_SEEDER="$$seeder" AGENT_EVAL_TRANSPORT="$$transport" \
				PRODUCTION_MODEL="$$production"; \
		fi

$(AGENT_EVAL_MODEL_TARGETS): _agent-eval-matrix-model-%:
	@set -eu; \
		runs="$(RUNS)"; \
		if [ "$(AGENT_EVAL_RUNS_EXPLICIT)" != 1 ]; then \
			if [ "$(MODE)" = nightly ]; then \
				if [ "$*" = "$(PRODUCTION_MODEL)" ]; then runs="$(AGENT_EVAL_NIGHTLY_PRODUCTION_RUNS)"; \
				else runs="$(AGENT_EVAL_NIGHTLY_OTHER_RUNS)"; fi; \
			else runs="$(AGENT_EVAL_WEEKLY_RUNS)"; fi; \
		fi; \
		$(MAKE) --no-print-directory _agent-eval-matrix-run AGENT="$(AGENT)" MODEL="$*" \
			PRODUCTION_MODEL="$(PRODUCTION_MODEL)" MODE="$(MODE)" RUNS="$$runs" JOBS="$(JOBS)" \
		AGENT_EVAL_SUITE="$(AGENT_EVAL_SUITE)" AGENT_EVAL_SEEDER="$(AGENT_EVAL_SEEDER)" \
		AGENT_EVAL_TRANSPORT="$(AGENT_EVAL_TRANSPORT)"

_agent-eval-matrix-run:
	@set -eu; \
		output="agents/evals/results/$(AGENT_EVAL_STAMP)-$(AGENT)-$(MODEL)"; \
		agent_suffix=; if [ "$(MODEL)" != "$(PRODUCTION_MODEL)" ]; then agent_suffix="-eval-$(MODEL)"; fi; \
		config=agents/evals/acceptance/promptfooconfig-clerk.yaml; \
		if [ "$(AGENT_EVAL_TRANSPORT)" = a2a ]; then config=agents/evals/acceptance/promptfooconfig-hermes-a2a.yaml; fi; \
		export AGENT="$(AGENT)" MODEL="$(MODEL)" PRODUCTION_MODEL="$(PRODUCTION_MODEL)"; \
		$(MAKE) --no-print-directory acceptance-sets ACCEPTANCE_SETS="$(AGENT_EVAL_SUITE)" \
			ACCEPTANCE_RUNS="$(RUNS)" ACCEPTANCE_PUBLIC=1 \
			AGENT_EVAL_SINGLE_SUITE="$(AGENT)" AGENT_EVAL_AGENT_SUFFIX="$$agent_suffix" \
			ACCEPTANCE_MATRIX=1 CLERK_TRANSPORT="$(AGENT_EVAL_TRANSPORT)" \
			ACCEPTANCE_SEEDER="$(AGENT_EVAL_SEEDER)" ACCEPTANCE_A2A_CONFIG="$$config" \
			ACCEPTANCE_OUTPUT="$$output" AGENT_EVAL_JSONL="$$output/case-results.jsonl"

# The pattern target runs one model lane; the parent caps these lanes with JOBS.
# Each lane writes a separate result folder so its case records and bar stay attributable to that model.

# Each suite uses its own tracker project, so the suites run in parallel, each with its own results folder.
# JOBS lowers the parallelism when the caller key's rate limit is reached.
JOBS ?= 6
AGENT_EVAL_STAMP := $(shell date -u +%Y%m%dT%H%M%SZ)
agent-eval-all:
	@$(MAKE) --no-print-directory -k -j$(JOBS) --output-sync=target $(addprefix agent-eval-suite-,$(ACCEPTANCE_SETS:.yaml=))

agent-eval-suite-%:
	@$(MAKE) --no-print-directory agent-eval AGENT="$*" RUNS="$(RUNS)" ALIAS="$(ALIAS)" ACCEPTANCE_OUTPUT="agents/evals/results/$(AGENT_EVAL_STAMP)-$*"

agent-eval-dropin:
	$(if $(strip $(AGENT)),,$(error AGENT is required; use make agent-eval-dropin AGENT=<suite> WEAK=<alias>))
	$(if $(strip $(WEAK)),,$(error WEAK is required; use make agent-eval-dropin AGENT=<suite> WEAK=<alias>))
	@if [ "$(firstword $(MAKEFLAGS))" = "n" ]; then \
		$(MAKE) --no-print-directory agent-eval AGENT="$(AGENT)" RUNS="$(RUNS)" ALIAS=; \
		$(MAKE) --no-print-directory agent-eval AGENT="$(AGENT)" RUNS="$(RUNS)" ALIAS="$(WEAK)"; \
	else \
		set +e; \
		$(MAKE) --no-print-directory agent-eval AGENT="$(AGENT)" RUNS="$(RUNS)" ALIAS=; \
		status=$$?; \
		if [ "$$status" -ne 0 ]; then printf 'dropin %s: FAIL (current alias failed the bar)\n' "$(AGENT)"; exit 1; fi; \
		$(MAKE) --no-print-directory agent-eval AGENT="$(AGENT)" RUNS="$(RUNS)" ALIAS="$(WEAK)"; \
		status=$$?; \
		if [ "$$status" -eq 0 ]; then printf 'dropin %s: FAIL (weak alias %s passed)\n' "$(AGENT)" "$(WEAK)"; exit 1; fi; \
		printf 'dropin %s: PASS\n' "$(AGENT)"; \
	fi

# The Slack checks of one agent, in its channel: MODE=nightly runs them once, MODE=weekly three times.
# The runner sets EVAL_SLACK_TOKEN, EVAL_SLACK_CHANNEL, EVAL_SYSTEM_QUESTION, EVAL_SYSTEM_ANSWERS and ACCEPTANCE_SEED_URL/_TOKEN.
.PHONY: agent-eval-slack
agent-eval-slack:
	$(if $(strip $(AGENT)),,$(error AGENT is required; use make agent-eval-slack AGENT=<name> MODE=nightly))
	@$(MAKE) --no-print-directory acceptance-sets MODE="$(MODE)" \
		ACCEPTANCE_SETS=agents/evals/slack/daily.yaml \
		ACCEPTANCE_RUNS="$(if $(filter weekly,$(MODE)),3,1)" ACCEPTANCE_PUBLIC=1 ACCEPTANCE_MATRIX=1 CLERK_TRANSPORT=a2a \
		ACCEPTANCE_SEEDER=agents/evals/slack/label.py ACCEPTANCE_A2A_CONFIG=agents/evals/slack/promptfooconfig.yaml \
		AGENT_EVAL_SINGLE_SUITE="$(AGENT)" ACCEPTANCE_OUTPUT="agents/evals/results/$(AGENT_EVAL_STAMP)-$(AGENT)" \
		AGENT_EVAL_JSONL="agents/evals/results/$(AGENT_EVAL_STAMP)-$(AGENT)/case-results.jsonl"

test: check-dify check-sim check-langflow check-index check-hermes
	$(PYTEST) -q agents/judges
