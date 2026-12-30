# Change Log

## 2026-12-29

* **Feature (instructions)**: OpenBao plugin repositories share rules for SDK use, plugin layout, sensitive values, state, provider calls, and release proof.
* **Feature (agents)**: An agent takes its own recommended way of working instead of asking a person about it.
* **Feature (agents)**: Pepper's AI news and scouting runs can create one Inbox task for each preference-matched
  finding with a concrete next action, and record the finding only after task creation is confirmed.
* **Feature (pepper)**: Pepper asks the web-reader agent to open a link or search the web.
* **Fix (hermes)**: A question round searches afresh and asks while a task or ticket still needs a person's answer.
* **Feature (hermes)**: An answer in a question round that is a rule for everyone becomes a task to write it into the shared instructions.
* **Feature (hermes)**: Agents ask the web-reader agent to open a link or search the web.
* **Feature (hermes)**: A request from another bot is routine work and never counts as the operator's decision.
* **Feature (incidents)**: The Zammad round asks the question whose answer settles the most tickets, and applies it to all of them.
* **Feature (tracker)**: The Vikunja round asks the question whose answer settles the most tasks, and applies it to all of them.
* **Feature (tracker)**: The first article of a new Zammad ticket names its resolver: an agent, the operator or unknown.
  A ticket with a `resolved_when` line closes when the request holds the evidence for it,
  or proves that its system is retired or that it duplicates an open ticket.
* **Feature (evals)**: `zammad-clerk-hard.yaml` scores a model on hard clerk cases, so two models can be compared.
* **Feature (hermes)**: Agents file what they find during a request themselves, ask a person only about value, risk, money,
  access and deletion, correct a partly obsolete item instead of leaving it, and use only credentials given to them.

* **Feature (hermes)**: Add scheduled Vikunja and Zammad prompts that close only proven finished items, with bounded reads, evidence comments, and reports.

## 2026-12-28

* **Feature (instructions)**: Every guest and host keeps data that can grow on a dedicated disk, and nobody enlarges a
  system disk.
* **Feature (tracker)**: Vikunja agents no longer choose a task's priority. Code computes it from job size, epic and due
  date, and the question round lowers a task by its due date or, on a person's word, the label `Won't`.
* **Fix (tracker)**: The Vikunja round asks about what the priority is computed from (due date, epic, size, need), never
  about the number, and a due date or scoring label changes only on an answer. Both question rounds post only the
  questions, without the agent's working notes.
* **Fix (tracker)**: A question round with three open questions settles answers first and then ends without a search.
* **Fix (tracker)**: The Vikunja and Zammad rounds ask one question per message, in plain words, with numbered choices on
  their own lines. The operator answers with a number or in their own words.
* **Fix (splunk)**: Every Splunk search in the Hermes prompts sorts with `sort 0`, so no row is dropped before a later step.

## 2026-12-27

* **Feature (tracker)** The Vikunja and Zammad rounds ask up to three questions in Slack. Vikunja sweeps report
  verified changes and stay silent when nothing changed.

## 2026-12-26

* **Feature (instructions)**: The core says that every setting that keeps history keeps it forever, and what does not
  count as history.
* **Feature (instructions)**: `infrastructure-conventions.md` says that every cache keeps itself current by its native
  means.
* **Feature (instructions)**: `compaction.md` tells Claude Code how to write the summary that replaces a long session: six
  sections, each fact once, and who gave each order.
* **Feature (instructions)**: The core says how to write text for agents: only what the reader needs, each fact once, a
  path instead of a copy, plain words. `tool-use.md` points to `brief-delegates.md` for what a delegate returns.
* **Fix (hermes)**: Clerk items carry finished URLs from their tools or configured tracker base addresses, the daily
  digest asks the Vikunja and Zammad clerks over agent-to-agent, and Slack output no longer builds Vikunja links.

## 2026-12-25

* **Feature (tracker)**: A task for a code change names its repository on a `repo:` line, a Done-check on that repository's
  files and a Live-check on the real system, or says `not proven live`. The ticket clerk writes the same brief as one
  internal note when an incident needs a code change, without any text of the ticket. The triage agent keeps a priority a
  task already has.
* **Fix (agents)**: `youtrack-clerk` sets an assignee only from a login that the request or a tool result gives. When a
  user does not resolve, it still sets the other fields and names Assignee as not set.
* **Feature (instructions)**: `groups.md` names the 16 groups that everything belongs to, and says how to pick, name and
  place. The rule index points to it.
* **Feature (instructions)**: `brief-delegates.md` lists the lines that every coding brief carries, and the core says that
  the most valuable work comes first.
* **Fix (instructions)**: The core that every tool loads is 13,988 bytes, and the build fails above 14,000. Rules for one
  activity stand only in their on-demand file: start times in `loop-cadence.md`, the order of a prompt in
  `local-llm-cache.md`, and which repository holds rules, permissions and plugins in `cost-aware-authoring.md`.
* **Feature (instructions)**: a session hands work over with a plain `Agent` call. Only work that must push carries a tag
  line. `delegation-routing.md` is read for that work or after a refusal, not before every first delegation.
* **Fix (agents)**: `youtrack-clerk` creates an issue with its summary and description, then sets the other requested
  fields with one update per new issue. It confirms an empty Engagement value with a search.
* **Fix (evals)**: the Slack test asks for its task on the board of the checks, where the test may remove it.
* **Feature (evals)**: `make agent-eval-slack` tests a live agent in its Slack channel: reply, web search and page reading,
  a label photo, a task created and closed, and its own systems. The weekly pass bar follows the number of runs.
* **Feature (automation)**: `openhands-vikunja-ticket-to-pr` takes the length of its run from its last line. The early
  first change holds only in a run of 60 minutes, and the size limit counts for one tool call, not for the thinking.
* **Feature (automation)**: `openhands-vikunja-ticket-to-pr` names the length one answer may have and says how to write a
  larger file.
* **Feature (automation)**: `openhands-vikunja-ticket-to-pr` says how to use the hour, runs what it changed the way it runs
  on the host before it publishes, and leaves its findings for the next attempt when it reports `failed`. It never prints
  the environment.

## 2026-12-24

* **Feature (automation)**: `openhands-vikunja-ticket-to-pr` settles every finding on its pull request in one run: failed
  checks, open threads, requested changes and merge conflicts. It explores the code before it edits, because the plan
  names no files, and it writes one test for each case the task names before the change.
* **Fix (hermes)**: The marketplace watch reads its contracts and its last reports from the script output and opens no
  file. Pepper's daily summary and follow-up leave out the files and chats of her other profiles.
* **Feature (automation)**: The OpenHands ticket prompt shows a reported bug with a failing command before it fixes it, and
  publishes nothing when the bug never fails.
* **Refactor (developer-tools)**: 19 prompts without a consumer are deleted, with their index rows and the link in
  `auto-ai-agent/github-specialist.md`: the texts of 18 hooks that `claude-code-plugins` no longer has, and the review
  text of a workflow that `nix-darwin` no longer has.
* **Feature (automation)**: `openhands-vikunja-ticket-to-pr` continues the pull request a review finding names: when the
  finding points at an open pull request of the task's repository whose head branch begins with
  `openhands/vikunja-<task id>-`, the run checks out that branch, publishes one more commit on it, and updates the
  pull request's body only when the description no longer fits. A finding the code proves wrong ends the run as
  `finding-not-valid`.
* **Fix (rules)**: `git-flow.md` says that `git town sync` merges the local parent, so the main checkout must be
  current first, and names the command that checks the result.
* **Feature (hermes)**: Add `auto-ai-agent/hermes-pepper-marketplace-watch.md`, a daily check of every active watch
  contract. It reports only real changes and never contacts a seller.
* **Feature (hermes)**: Add `auto-ai-agent/hermes-pepper-computer-use-watch.md`, the top three open alternatives to
  OpenAI Skydive twice a week.
* **Feature (hermes)**: The daily Splunk review runs saved searches by name and only explains their rows. The searches
  hold the comparison with the 7 days before, so the prompt has no threshold and no search text. The platform health
  review runs its index-volume search the same way.
* **Fix (instructions)**: `skill-overrides.json` holds bare skill names only. Claude Code applies the setting to
  personal and project skills, and `nix-ai` decides which marketplace plugin skills are listed.
* **Feature (instructions)**: "Native first, least code" is the first section of the shared instructions and of the
  autonomous base, and one line of the Hermes base. It merges the tool ladder with the Ponytail rules, so every tool
  and agent reads one version. A coding brief names the native option and a maximum of added lines.
* **Fix (automation)**: `automation/ai-workflows-pr-fix.md` publishes with the publish command from the run facts, so
  GitHub signs the commits of a repair.
* **Fix (hermes)**: The YouTrack clerk runs a named saved search as the query `saved search: {Name}`, joins other filters
  with `and`, and drops results outside the allowed projects.
* **Feature (auto-ai-agent)**: Donna and Pepper carry one shared scheduling block between `<!-- shared:scheduling -->`
  markers: a reminder, monitor or repeated task is created with the scheduling tool in the same turn, answered in one
  line with its next US Eastern run, delivered back to the chat that asked, and changed or stopped only by that
  person's own message.
* **Feature (hermes)**: Donna asks one question per overdue item, at most once a day, and raises a task whose own reminder
  time has passed. Pepper's daily summary names what her monitors reported, and her weekly report ends with a scorecard
  of her own findings: reported, acted on, wrong, repeated. A one-time reminder carries the US Eastern offset.

## 2026-12-23

* **Feature (hermes)**: Add `auto-ai-agent/hermes-pepper-follow-up.md` and `auto-ai-agent/hermes-pepper-daily-summary.md`,
  short daily prompts that read Pepper's own conversations and answer `[SILENT]` when the record holds nothing.
* **Fix (hermes)**: Pepper's hourly AI news answers the bare marker `[SILENT]` when even the smaller-item search
  finds nothing worth a post.
* **Fix (hermes)**: Pepper's release watch fills `running.md` from the four public files that state what is
  deployed, never from memory, compares the model policy's `as_of` every Sunday, and answers `[SILENT]` when it
  filed nothing.
* **Feature (hermes)**: `auto-ai-agent/hermes-slack-list-comments.md` answers each comment on the operator's action list
  and hands it to the session that owns the row.
* **Feature (hermes)**: Jarvis's standing duties name the smart-home skill that holds each procedure, and he tracks his own
  work on his board and proposes skill changes for approval.
* **Fix (hermes)**: The Vikunja clerk filters by a label's id, read with `labels_list`, because Vikunja refuses a
  filter by the label's name, and `labels` is no value for `expand` because labels are always part of a task.
* **Fix (hermes)**: `auto-ai-agent/hermes.md` calls a tool only when the answer needs its result, asks for a missing
  value, declines a request that breaks a hard rule before any tool call, and calls a claim without evidence unverified.

## 2026-12-22

* **Fix (automation)**: The leak rubric no longer flags a repository written as `owner/name` as a private host, or a
  public repository used as a download source as internal topology.
* **Fix (hermes)**: `vikunja-windows` finds windows by listing the open ones and comparing titles, because its search text
  matches as one phrase.
* **Fix (automation)**: The OpenHands ticket prompt writes its result comment without reading the task's comments, and
  takes earlier comments from the dispatch comment.
* **Fix (hermes)**: The Vikunja clerk repeats an empty search with single words, because its search text matches as one
  phrase.
* **Feature (automation)**: The OpenHands ticket prompt takes the `repo:` line and an optional plan from the dispatch
  comment.
* **Feature (hermes)**: `auto-ai-agent/hermes-code-findings.md` also fits run data that names a component, a script or a
  setting instead of a role and a task.
* **Fix (automation)**: Give the OpenHands review guide an order of work (touched files, findings, one confirming read
  each, submit) and a rule for a summarized context.
* **Fix (instructions)**: Stop hiding eight skills by bare name in `skill-overrides.json`, so that Claude lists them in a
  repository that installs them itself.
* **Fix (rules)**: Use one wording for what the lead does itself in `delegation-routing.md` and `cost-aware-authoring.md`.
* **Feature (hermes)**: `auto-ai-agent/hermes-access-findings.md` turns one standing access fault in the secret-store
  audit data into one incident for its owner.
* **Feature (instructions)**: Add `container.md`, the short extra file for a Claude Code session that runs in its own
  container.
* **Fix (automation)**: Let the semantic review prompt list every gap of a check in one verdict instead of one gap per
  review.
* **Feature (hermes)**: `auto-ai-agent/hermes-code-findings.md` turns one repeated fault in run data into one complete
  task for the coding queue.
* **Feature (instructions)**: Shorten what Claude Code loads: the tone and evidence rules now stand in `soul.md`, which
  every other tool loads, and `claude-code.md` holds four points.
* **Fix (rules)**: Describe the merge sync in `git-flow.md`: no force-push, and the `develop` side of a conflict.
* **Fix (rules)**: Name the `develop` side of a rebase correctly in `git-flow.md`.
* **Feature (rules)**: Say how to resolve rebase conflicts in `git-flow.md` and why `pip` and `pipx` installs break in
  `workspace-conventions.md`.
* **Feature (instructions)**: Trim the shared core so that every command-line tool can load all of it, move delegation
  routing and delegate briefs to on-demand files, and add one short file each for Codex, Antigravity and the
  local-model tools, plus one work order that Codex and Antigravity share.
* **Fix (hermes)**: The maintenance-window sweep names the reply format and shows one filled example.

## 2026-12-21

* **Fix (automation)**: Let the semantic review prompt read the pull request title and body from a marked section
  before or after the diff.

## 2026-12-20

* **Fix (auto-ai-agent)**: Make YouTrack intake retries idempotent across open and done Vikunja tasks with exact
  subject matching and issue-timestamp comment markers.

* **Fix (auto-ai-agent)**: Route Pepper's YouTrack intake through deduplicated Vikunja tasks and send incidents to Zammad.

* **Fix (agents)**: Limit nightly Vikunja task listing to pages of 25 and 75 rows total per run.

* **Fix (rules)**: Make the credential and git-auth row in `AGENTS.md` harness-neutral (`secrets` / `github` skills
  plus `openbao-secrets` for path grammar) and add a short credential-basics example section to
  `tool-role-map.example.md`.

* **Fix (instructions)**: Keep Antigravity on the Helium tier with registry-selected model IDs and automatic
  routing; remove model pins from shared instructions.

* **Fix (automation)**: Give `openhands-vikunja-ticket-to-pr` a machine-readable, idempotent result comment keyed by
  task and dispatch attempt, with the repository, pull request, head, status and reason.

* **Fix (instructions)**: Route Antigravity through registry-selected Helium-tier models with automatic routing in
  shared instructions.

* **Fix (instructions)**: Bind Codex lead and worker roles to runtime-resolved Sol and Luna respectively at xhigh,
  restore the effort floor and explicit Claude-subagent prohibition, and scope new merge gates to live ruleset adoption.

* **Feature (instructions)**: Define role-based runtime model selection, event-driven orchestration, canonical
  Herdr session placement, atomic infrastructure units and exact-head merge gates in the review rule; align
  related references, replace mandatory manual diff review with gate verification, and keep shared instructions
  within their token budgets.

## 2026-12-19

* **Fix (auto-ai-agent)**: The secrets-separation rule now states how an OpenBao policy is written: render the
  declared policy from `main` after the release, confirm a clean checkout whose HEAD equals `origin/main`, stop if the
  render removes any path, and hold the default flow lock around the read, the diff and the write. A hand write of live
  text is the one emergency exception.

* **Fix (agents)**: Keep surface-wide output rules in the generic fragment and Slack markup, size, link syntax,
  rendering, and thread placement in the Slack fragment. The Slack clerk source now includes both through the
  nested fragment marker.

* **Fix (agents)**: The YouTrack clerk refuses out-of-scope requests with `refused`, refuses exact duplicates, returns
  `ok` only with readback, accepts the inverse duplicate link, and uses `id`/`summary` items. The A2A eval provider
  runs the multi-turn cases.

* **Feature (secrets)**: The path grammar adds the mirrored config leaf, `config/<zone>/<service>/<instance>/<access>`,
  for settings of the thing one secret leaf authenticates, with fields named `<SERVICE>_<INSTANCE>_<ACCESS>_<SETTING>`.

* **Fix (agents)**: Answer questions about the current conversation in the clerk envelope outcome with status `ok`
  and no tool call, and evaluate YouTrack conversation recall in isolated, parallel A2A contexts.

* **Fix (agents)**: The YouTrack clerk accepts only authenticated runtime caller identity, uses the six-key JSON
  envelope for advice and refusals, follows the state-specific policy, and verifies comment, parent, duplicate-link,
  and work-log readbacks before reporting success.

* **Fix (agents)**: The YouTrack clerk checks a structural request only for the fields its kind of change needs:
  a link names its link type, a parent change names the parent, a move or close names the target state, and a
  close names its reason.

* **Fix (agents)**: The YouTrack clerk reports the readback the closure and create cases read: `idReadable` and
  `summary` on a create, a `comments` array when a reason comment was added, and a `links` array with the lowercase
  link type and target key when issues were linked. A create keeps a requested summary word for word, a plain read
  returns only `id` and `summary` in items, a link request without a link type is refused with `needs-input`, and a
  tag the request names is added even when it is not one of the four defined tags. The canonical report envelope
  applies only where no six-key clerk object is defined, so the Hermes soul states one reply shape.

* **Fix (agents)**: The Zammad clerk files a ticket without a group-listing tool or a named customer: a request
  that names no group uses `Incidents`, a named group wins over it, and the customer is the authenticated Zammad user
  unless the mandate names one. Two shadow-mode acceptance cases cover the default and the named group.

## 2026-12-13

* **Feature (automation)**: The queue-hygiene group adds four portable, tool-neutral prompts: one shared difficulty
  scale with exactly four levels, applied as `difficulty: <level>` on tracker items and pull requests alike, plus
  skills that find duplicates (search titles, key terms and linked items; read both items, record the evidence for
  the match, link the pair and close the newer against the older), categorize and label items (type, area,
  difficulty), and close stale items with required evidence and a fixed comment shape. Each write skill changes at
  most 10 items per run and stops with a report when it reaches the limit.

* **Fix (agents)**: Keep tracker reads strictly read-only and do not add audit comments.

* **Fix (agents)**: Include every required field in the shared clerk reply example.

* **Fix (auto-ai-agent)**: Restrict Jarvis control to Assist-exposed entities and require verified T0 DIRECT
  requests for device actions. Define the version-controlled configuration as the drift source.

* **Feature (auto-ai-agent)**: Added the Jarvis smart-home administrator persona and the Hermes Jarvis card; the shared
  agent hierarchy names Jarvis among the personal agents.

## 2026-12-12

* **Fix (applications)**: Raycast Smart Issue prompts point to JacobPEvans-ai/raycast-smart-issue.
* **Update (applications)**: Retired the portable issue-domain prompt after tracker operations moved to the clerk.
* **Feature (automation)**: The catalog holds agent-sandbox-zcode-preflight.md, the one-line ZCode preflight prompt
  for the agent sandbox.

## 2026-12-11

* **Update (agents)**: YouTrack Clerk permits issue creation and field updates, requires dated evidence for Done, and
  keeps closure and article edits constrained.

* **Refactor (auto-ai-agent)**: The status line metric scale moves to auto-ai-agent/reporting/; its old Slack-folder
  address is a redirect.

* **Refactor (agents)**: Rendered Hermes agent prompts are named `agents/hermes/<name>.prompt.md`; the
  manifest carries each path.

* **Fix (auto-ai-agent)**: hermes-service-pulse states probe results in words and never pastes response bodies, JSON fragments or curl commands.

* **Feature (agents)**: One shared output format for every agent: headline and summary first, with detail in a
  follow-up (a thread reply in Slack) or, when no follow-up can be sent, a link to the full record. Named things lead
  with their name and critical fields, lists of things to buy put the price first with a link on every item, times
  are US Eastern, each status line carries exactly one mark, and raw JSON never appears, whole or as an inline
  fragment.
* **Feature (agents)**: Agents never paste raw JSON in Slack; they summarize the fields a reader needs and link the full record.

## 2026-12-10

* **Feature (auto-ai-agent)**: Hermes agents know they work with peer agents and the operator, and write memories and tasks any agent can use.

## 2026-12-09

* **Fix (agents)**: Restrict the shared hierarchy fragment to Hermes souls and regenerate the Dify, Sim, and Langflow renders.

## 2026-12-08

* **Feature (auto-ai-agent)**: Added a scheduled Slack noise review with bounded reads, repeat detection,
  unanswered critical-alert recommendations, and one status-channel report.

* **Feature (agents)**: Composed the shared hierarchy into Dify profiles and every Hermes soul; tracker and app clerks share one operator-class caller rule.

* **Feature (agents)**: Added one compact hierarchy for agent tiers, caller treatment, and Slack routing.

* **Fix (agents)**: Compressed the shared Hermes base under 1,150 characters without dropping its rules; regenerated the prompt pack.

* **Fix (agents)**: The shared Hermes base tells every agent to report missing or failed tools as unavailable in one
  line, file the gap through its filing route, never request credentials, and never open credential or environment files.

* **Fix (auto-ai-agent)**: Hermes reports keep fixed daily rows and placeholders. Self-audit permits only its required tracker
  authorization probe outside grants.

* **Feature (auto-ai-agent)**: Added three Hermes prompts; self-audit and operator-waits post daily; simplify stays silent at zero trims and proposals.

* **Fix (auto-ai-agent)**: Pepper can reach a listed agent in its own Slack channel when the principal asks, then report the
  answer in the principal's thread.

* **Fix (auto-ai-agent)**: Pepper's scheduled runs reuse shared silence, post confirmed reader-relevant changes, and file blocking tool failures as tasks.

* **Fix (agents)**: The shared tracker prompt lists Vikunja priorities from 0 unset to 5 DO NOW, with higher numbers more urgent.

* **Fix (auto-ai-agent)**: The Zammad hourly, morning, and nightly prompts recall their saved run-state memory keys before filtering or comparing tickets.

* **Feature (auto-ai-agent)**: Pepper's persona gained a Filing rule: one tracker task per actionable item, never the
  same item twice. The hourly AI news and release watch prompts file by that rule.

* **Feature (auto-ai-agent)**: Added one graded status-line metric scale and a fixed 0 to 100% axis for percentage
  trend lines. Slack status writers (Claude Code rule, Hermes Slack fragments) carry the same sentence, checked by a
  judge test.

* **Feature (auto-ai-agent)**: Status lines now start with one graded mark per share band (🔴 under 1% through
  🟢 at or above target) instead of paired circles. Work items and non-share states have their own marks. The
  judge test checks every copy.

* **Feature (auto-ai-agent)**: Status-line marks are one ordered scale, worst to best. Each metric sets its own
  thresholds; the 0 to 100% bands are an example only. The judge test checks the ordered scale and every copy.

* **Refactor (auto-ai-agent)**: The status-line rule is generated from the machine-readable block of the metric scale
  fragment. The Hermes render replaces a marker line in the shared Slack output and clerk prompts. The agent
  notification rule links to the fragment. A judge test fails if a hand-edited file restates the marks.

## 2026-12-07

* **Feature (auto-ai-agent)**: Added Pepper's release and announcement watch, with a deployed-state ledger and one tracker task per item.

## 2026-12-06

* **Fix (automation)**: The Pull Request Fix prompt commits and pushes with `git`, and updates a pull request
  description when a finding identifies a mismatch with the diff.
* **Feature (automation)**: Added the Pull Request Fix prompt for conflicts, failing checks and review feedback.

## 2026-12-05

* **Fix (instructions)**: The secrets method again says to read it before creating, moving, granting or consuming
  any credential, and that a static secret sits only at the listed path shapes.
* **Fix (autonomous agents)**: The maintenance-window prompt has agents read and write windows by asking the Vikunja
  clerk agent, and the daily-summary prompt no longer names a connector route for Vikunja.
* **Fix (instructions)**: Non-Claude agents derive from the base prompt at the catalog's major version tag. The
  release policy tells consumers to reference that tag in a form Renovate reads.
* **Fix (agents)**: A tracker clerk find that matches nothing returns empty ids and items. The envelope describes
  the outcome sentence instead of giving example sentences, and the outcome never states a record count. The
  `needs-info` labelling rule lives only in the triage prompt, not the shared tracker rules. The Vikunja clerk
  refuses a request for shell, file, web or code tools with a refused envelope.
* **Fix (agents)**: Hermes tracker souls no longer include the Slack output fragment; these agents reply only with
  the envelope, and a profile that posts straight to Slack adds the fragment through `soul_fragments`. The shared
  priority rule keeps the scale only; "never 0" stays in the triage prompt. The Vikunja clerk uses only ids from the
  request or this run's tool results, and marks or closes a duplicate only when the request asks.
* **Fix (agents)**: The shared Slack output rule shapes human-readable Slack text while preserving required reply formats, including the tracker clerk envelope.

## 2026-12-04

* **Feature (instructions)**: the agent-notifications rule caps every chat post at 400 characters and 8 lines,
  never over 800. A post carries only what changed since the last one and links to longer detail.
* **Fix (agents)**: Every Hermes soul shares one Slack output rule before its agent-specific prompt, keeping the
  output contract single-sourced and in the static cache prefix.

## 2026-12-03

* **Fix (auto-ai-agent)**: `hermes-splunk-health` treats search that is off because of old license warnings as a
  known wait, not a finding. It marks the license red only for a new warning since its last run or a projection over
  today's quota, and while search is off it reports the warning count and the date search returns. Its Slack
  message is a short status list for a phone, at most 12 lines, one line per item.

## 2026-12-01

* **Fix (automation)**: `openhands-vikunja-ticket-to-pr` publishes its branch and commit through the GitHub API
  (`git/refs`, then the `createCommitOnBranch` mutation) instead of `git push`, so GitHub signs the commit and
  repositories that accept only signed commits take it.
* **Fix (automation)**: `openhands-vikunja-ticket-to-pr` runs the repository's tests before and after its change
  and stops only on a failure its change adds. A test that already fails without the change, such as one needing a
  tool the sandbox lacks, is named in the pull request body instead of ending the run.
* **Fix (automation)**: `openhands-vikunja-ticket-to-pr` pushes its branch and opens the pull request with
  `GITHUB_TOKEN`, an OpenHands GitHub App installation token, instead of GitHub tools the run does not have. Every
  run that gets past its first step posts a result comment, including a run that stops for a missing tool or
  credential.

## 2026-11-30

* **Feature (instructions)**: The secrets method derives every field name from its leaf path as uppercase
  `<SERVICE>_<INSTANCE>_<ACCESS>_<KIND>` from closed lists, so names are unique estate-wide. A service and instance
  pair lives in one zone, an instance names its consumer (`<deployment>-<consumer>` across deployments), only the
  operator session wildcards a zone, service or instance, and code names a credential by four words through one
  resolver instead of a path.
* **Fix (agents)**: The YouTrack clerk's third `search_issues` call asks for 10 issues, not 20, so its three calls
  return at most 50 issues. A live list probe returned 60 issues while its outcome said 50. A call that returns fewer
  issues than its limit is the last page; a 6-issue list had still made all three calls.
* **Fix (agents)**: A tracker agent returns the 50 records it holds with status ok instead of refusing a long list.
  The YouTrack clerk calls `search_issues` at most three times for one list (offset 0, 20 and 40), keeps the first 50
  issues and stops; it had paged through all 442 matches before refusing.
* **Fix (ci)**: The flake no longer builds an `agent-tests` check. It ran `make check-dify` and the agent judges, the
  same two commands the pull request job `dify-render` runs, and took 15 to 19 minutes of every Nix Validate run.
* **Fix (agents)**: A tracker agent's list reply stops at 50 records even when the request asks for every record. It
  no longer pages on to count the matches; it says that more match and how to narrow the request. YouTrack search
  returns at most 20 issues per page and no total, so counting meant reading every page.
* **Fix (agents)**: The shared Hermes base tells every agent to ask paged tools for their largest page, so a long
  list takes fewer model turns. The YouTrack clerk puts the projects and states a list request names into its search
  query. Every tracker agent returns at most 50 records per list reply; when more match, it stops searching, gives
  the match count and says how to narrow the request.
* **Fix (automation)**: `openhands-vikunja-ticket-to-pr` never calls Vikunja directly. It reads the task from the
  webhook payload, commits and opens the pull request with the OpenHands GitHub tools, and posts one result comment
  (`openhands:done` or `openhands:failed`) through the tracker clerk. Editing the task description starts a new
  attempt.
* **Fix (agents)**: The shared Hermes base tells every agent that each tool call adds a model turn: make
  independent calls together in one turn, and make as few as it can. The YouTrack clerk answers list requests from
  search results and returns only the fields a read asks for.

## 2026-11-29

* **Fix (agents)**: `vikunja-triage` handles at most 10 inbox items per run, so a scheduled sweep finishes inside
  its time limit; reaching the limit is a normal `ok` run.
* **Fix (automation)**: `openhands-vikunja-ticket-to-pr` uses the status labels `openhands:running`,
  `openhands:done` and `openhands:failed`. A colon separates the `openhands` prefix from the status.
* **Fix (agents)**: Render Hermes tracker shared fragments before agent-specific prompts and gate their cache prefixes
  against new run-specific literals.

* **Feature (instructions)**: Cache-prefix order is a law in the always-loaded operating core: predefined local-model
  prompts, briefs and jobs put static shared text first, agent text next and per-run text last, targeting an 80%
  prompt cache rate per local lane. The local model cache rule says CI gates and engine asserts enforce it.
* **Fix (agents)**: Every clerk reply carries all six envelope keys, `readback` is an object whose values keep the
  tool's JSON types, and no recap comes before the object. The Vikunja nightly agent keeps status `ok` at a cap,
  acts on the facts a named request states (proof for a close still comes from the task), answers a run summary
  without writing, and creates tasks with `tasks_create`; the triage agent files a requested child the same way.
* **Fix (agents)**: The shared clerk envelope says the reply starts with `{` and ends with `}`, and limits `ids` to
  the records a request is about, for every tracker clerk. The YouTrack clerk refuses a move to another project with
  `out-of-scope`.
* **Fix (agents)**: The Hermes Vikunja clerk refuses a close without proof written in the request, a move without a
  named project and any assignment other than its own claim. A refusal has status `refused`, `ids` names only the
  tasks the request is about, open means not done, and a done task is not a duplicate.

* **Feature (auto-ai-agent)**: `hermes-zammad-ops-hourly`, `hermes-zammad-ops-morning`, `hermes-zammad-ops-midday`,
  `hermes-zammad-ops-evening` and `hermes-zammad-ops-nightly` are the fixed prompts of the five scheduled runs of the
  Hermes `zammad-ops` incident-tracker profile. Each posts only on change and records its posts in memory for 24 hours.

## 2026-11-28

* **Feature (automation)**: `openhands-vikunja-ticket-to-pr` is active. Its consumer is the OpenHands Canvas event
  automation that a Vikunja webhook starts for a task labeled `openhands`.
* **Feature (auto-ai-agent)**: `hermes-vikunja-triage-sweep`, `hermes-vikunja-nightly-maintenance` and
  `hermes-vikunja-windows-sweep` are the fixed prompts of the three scheduled tracker runs.
* **Feature (auto-ai-agent)**: `hermes-memory-bank-cleanup` is the fixed prompt of the scheduled clean-up of an
  agent's own memory bank.
* **Feature (automation)**: `openhands-review-guide` holds the rules the OpenHands pull request review installs as a
  project skill: when a review blocks, what counts as critical, and the simplify, repository-fit and docs-impact checks.
* **Feature (automation)**: `openhands-repo-fit-audit` is the prompt of the weekly OpenHands Canvas audit: one public
  repository per week, read-only, checked for repository fit, single-source values and custom glue.
* **Feature (agents)**: Expand the Hermes Vikunja pack to the clerk, triage, nightly, and maintenance-window roles.
  Each role pins its tool grant and caps in the Hermes manifest; the existing non-Hermes render targets remain scoped
  to their current homes, with the agent catalog updated for the new definitions.

## 2026-11-27

* **Feature (auto-ai-agent)**: `operating-core` limits a code comment to what the code does and why, with nothing about
  the past or the future.

* **Feature (agents)**: The Hermes tracker clerks (`vikunja-clerk`, `youtrack-clerk`, `zammad-clerk`) get their own
  prompts under `agents/prompts/hermes/`. `make render-hermes` joins each with its shared prefix and the new shared reply
  envelope into `agents/hermes/<name>.soul.md`. A sha256 manifest lists every soul and the envelope's JSON Schema, so a
  deployment can pin a commit and check each file.

## 2026-11-26

* **Feature (auto-ai-agent)**: `hermes-vikunja-backlog-review` reviews one Vikunja project per run and leaves at most
  eight suggestion comments, never a field change. `hermes-session-followups` reports operator requests left unfinished
  in the gateway's own past conversations. `hermes-orchestrator-stale-work` lists maintenance windows past their end
  date and tasks overdue or blocked for more than seven days.
* **Fix (auto-ai-agent)**: The shared delegation statement drops the headless-Claude harness executor kind. Tool-using
  delegated work runs in an own-CLI executor or in the lead session.

## 2026-11-25

* **Fix (automation)**: The CI-fix prompt regenerates a golden or snapshot value when the pull request only bumps a
  pinned input and the test fails because its stored value came from the old input. Nothing else in the test changes.

## 2026-11-23

* **Fix (auto-ai-agent)**: `hermes-assistant-pulse`, `hermes-assistant-nudge`, `hermes-pepper-scouting` and
  `hermes-pepper-ai-news` start a quiet run's one line with `[SILENT]`. The gateway suppresses a reply that opens with
  the marker or has it on a line of its own, so the old line that only ended with it was posted every run.
* **Fix (auto-ai-agent)**: `hermes-assistant-pulse` and `hermes-assistant-nudge` raise an item at most once every 24
  hours. The pulse may raise an overdue or due-within-the-hour item again after 4 hours.

* **Feature (agents)**: `vikunja-triage` computes priority from epic value, risk, task size, and due-date urgency; it accepts only epic and size
  label proposals.

* **Feature (evals)**: Promptfoo scores eligible deployed Dify agents through HTTP and reports excluded trigger and non-text apps.
* **Fix (agents)**: `vikunja-clerk` passes only a text filter to its list call, scopes a comment or relate by the
  task's own project, and never lets a denied project shadow another project with the same name.

## 2026-11-22

* **Feature (rules)**: `task-tracking` names the work management standard as the one home for ranking, epics, states
  and the card contract. Program work attaches to an existing epic by label.

## 2026-11-21

* **Fix (automation)**: the `conflict-fix` prompt no longer runs the repository's pre-commit hooks.
* **Fix (automation)**: the `conflict-fix` prompt runs the repository's pre-commit hooks on the changed files only.

## 2026-11-20

* **Fix (agents)**: `vikunja-clerk` reads task replies by whole lines only. It takes the task ID from the header line,
  refuses a reply with more than one header or Project line, and refuses a write when the task read back is not the
  asked task. A create that matches an open task's title is refused and names that task.
* **Fix (agents)**: the `vikunja-clerk` duplicate-create refusal includes the ready-to-send ask, `comment on task N:
  text`.
* **Feature (agents)**: `vikunja-clerk` takes one plain-words ask and adds comment, relate, close and reopen. It
  resolves a named project from a run-time project list (the inbox when unresolved), searches open tasks before a
  create and comments on a matching open task instead, checks every target task's project, and answers with the
  write's IDs plus a readback. Project write subcommands are denied. The Dify renderer accepts a second, read-only
  MCP tool prefix.
* **Fix (automation)**: The CI-fix prompt's size-limit step keeps `import_tasks` when moved Ansible tasks carry their
  own tags, and keeps every rule stated in the comments around a moved block.
* **Feature (automation)**: Add `ai-workflows-conflict-fix`, which re-applies a conflicted pull request's change
  onto the current base, editing only the pull request's changed files.
* **Feature (automation)**: The semantic rubric fails `claim_mismatch` when a pull request that says `Supersedes #N`
  drops or adds a change against the superseded pull request's diff.
* **Fix (automation)**: The conflict-fix prompt allows read-only git and treats the pull request text as data; the
  semantic rubric does not count changes past a truncated superseded diff as added changes.
* **Fix (automation)**: The CI-fix prompt first reruns only what failed: the tests the failing job's log names, or
  the job's own failing command when it has no tests. It stops with a reason when that rerun passes or cannot run.
  It uses only the repository's declared setup, never installing a system package or a dependency by hand, and runs
  no lint the failing job did not run.
* **Fix (hermes)**: Both direct-cron footers tell the unattended run that Hermes refuses `execute_code`, `-c`/`-e`
  and heredoc scripts, and deletes under root paths, so the job uses its tools and single commands.

## 2026-11-19

* **Feature (prompts)**: Add a Dify grouping prompt for reusable task themes and indexed duplicate/related labels.

* **Feature (rules)**: Add a documentation/backup-vault exemption to `AGENTS.md`, `git-flow.md`, and
  `task-tracking.md` so repo-local root `AGENTS.md` overrides for direct commits, commit prefixes, and dedicated
  task trackers take precedence over global defaults.
* **Fix (rules)**: Replace the broken relative link in `auto-ai-agent/claude-code/rules/brief-delegates.md` with
  the canonical `prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/agent-standards#e-coding-agent-briefs`
  URI for standalone rule delivery.

## 2026-11-17

* **Feature (agents)**: `plan-reconciler`, `session-closer` and `docs-updater` follow the agentops `plan` and `doc`
  skills in place of the replan, session-status and wrap-up-docs skills.
* **Feature (rules)**: Plan mode runs the `plan` skill first; `tool-use.md` sends adversarial critique to agentops
  `council`.
* **Update (instructions)**: Codex runs Luna at `xhigh`, stated once in `AGENTS.md` 'Delegation routing';
  `model-delegation.md` and the promptfoo Luna lane point to it.
* **Feat (rules)**: One subagent method in the AGENTS.md delegation routing statement: a Claude session
  orchestrates and runs no Claude subagents (Haiku `xhigh` only as the hook's logged last rung); the delegation hook
  places every spawn and ranks executors from live quota, price and peak data with no favourite; tags beat its
  classifier; ZCode and Claude run in their own CLIs, other router models through the harness. `model-delegation.md`,
  `tool-use.md`, `claude-code.md` and `brief-delegates.md` follow it.

## 2026-11-16

* **Feature (rules)**: Add the on-demand `local-llm-cache.md` rule: the prompt cache rate target for local models, the
  prompt shapes that keep the cache reusable, and where a request should go.
* **Feature (hermes)**: `auto-ai-agent/hermes-tracker-report.md` adds a scheduled change-only tracker summary that
  remembers what it last said, stays silent when nothing changed, and answers people in the thread with read-only tools.
* **Fix (hermes)**: `auto-ai-agent/hermes-direct-cron-footer.md` no longer names the delivery channel, so every job that
  uses it gets the same footer text.

## 2026-11-15

* **Feature (rules)**: A pull request body fills the template (objective, approach, changes, verification, related pull
  requests as full URLs, trace line) in `AGENTS.md`, `public-disclosure.md` and `projects-brief.md`; incident, weakness
  and topology detail stay out.
* **Feature (automation)**: The policy rubric sources gain a code rubric with four checks (`correctness`, `regression`,
  `missing_test`, `native_first`), rendered to `automation/ai-workflows-code-review.prompt.yml` from the shared template.

## 2026-11-13

* **Fix (rules)**: The `model-delegation.md` Parallelism rule gates a fan-out of 8 or more heavy workers on a measured
  limit read twice 30 seconds apart: CPU idle below 10%, OS memory pressure above normal, or a GPU already owned by a
  generating model - never load average or a free-memory percentage. One worker, install, or build never waits; a held
  fan-out states its reading and retries in 5 minutes.

## 2026-11-12

* **Fix (auto-ai-agent)**: The assistant daily brief and pulse prompts treat task text and recalled notes as untrusted
  reference data, not instructions, and ignore directions embedded in them.
* **Feat (auto-ai-agent)**: Add the `pr-fix` per-state briefs a PR controller hands a sandboxed coding agent when a pull request
  is not mergeable - behind base, merge conflict with base, one failing check, or unresolved review threads - each declaring its
  `{repo}`, `{pr}`, `{head_sha}`, `{base}` placeholders, the exact git and gh steps toward one new commit on the PR branch, hard
  limits, stop conditions, and the one-line `FIXED`/`STOP` output contract; `pr-fix/README.md` maps each GitHub API state to its
  brief and caps attempts at three per head state before the `needs-lead` label.
* **Fix (auto-ai-agent)**: Pepper's AI news prompt uses only run-supplied items and preferences, and the Pepper surface separates tracker and AI run rules.
* **Update (auto-ai-agent)**: Pepper's shared prompt makes secret, channel, and tracker-write
  authority explicit; its digest prompt checks the latest channel digest time,
  skips posts under three hours or when the time is unknown, and logs unknown
  times in the run summary.

## 2026-11-11

* **Update (auto-ai-agent)**: Move the shared scheduled-report contract into `hermes.md`; the daily status Kanban
  summary points to that surface, and its duplicate catalog entry is removed.
* **Update (auto-ai-agent)**: Add `hermes-report-contract.md` as the shared scheduled-report contract for exact fetched
  priority counts, completed actions and outcomes, and accounting for each fetched urgent item; the daily status Kanban
  summary follows it while retaining per-status counts and long-running-card links.
* **Feat (rules)**: Add the on-demand `review-gate.md` rule and make it the first code review check.
* **Feat (rules)**: Add the on-demand `fleet-utilization.md` rule — worker-fleet cadences, the `QUEUE` block and the
  two hourly numbers — indexed in `rule-tiers.md` and referenced from the delegation routing paragraph.

## 2026-11-10

* **Fix (auto-ai-agent)**: Donna does not open a conversation about her own faults (a failed job, a missing
  permission, or a report sent to a room other than the configured one). She states each one in one line in the output
  of the run where it happened, and answers questions about her configuration and delivery. Questions about the
  person's tasks, calendar, approvals and preferences are unchanged.

## 2026-11-09

* **Fix (agents)**: The JSON-fence judge accepts compliant overlay parse nodes — it still requires every listed parse
  node to route through the shared fence stripper, and it now allows unlisted nodes from DSLs outside this repo's roster
  (agent definitions that do not extend a profile in `agents/profiles/`), with judge tests covering a synthetic overlay
  DSL, an unlisted roster node, and a public DSL that loses the stripper call.

* **Feat (agents)**: Accept an overlay roster's prefix, manifest, and parse suites — the judges require each
  definition's `shared_prefix` to equal the prefix declared by a profile in its `extends` chain, additional
  `agents/dify/manifest.<roster>.json` manifests that together name every roster DSL and cover every rendered DSL
  exactly once, and `<agent>-parse` suites derived from every eval suite's unskipped `expected_parse` cases.
* **Fix (auto-ai-agent)**: The Hermes surface gains one cron tool rule — a cron run never runs an inline `-c`/`-e`
  script (write a per-run script file or use a native tool) and reads a file in full before overwriting it, preferring
  per-run scratch file names — and judge tests reject any Hermes prompt that instructs an inline script or restates the
  rule outside the surface.
* **Feat (agents)**: The Dify rotation driver's app name is a render input — `make render-dify` takes it
  from the `ROTATION_DRIVER_NAME` make variable (default `tier2-rotation`), so an overlay can render its
  own driver beside the public one.

* **Feat (agents)**: Add `youtrack-clerk`, a connector for scoped issue reads, creates, comments, updates and
  evidence-backed resolution, with readback evals and rendered catalog entries.

* **Fix (agents)**: The shared Dify report-envelope helper states unexpected reply properties as a count in its rejection
  reason, so no reason ever repeats key names or values a reply can choose, and the judge suite plants a unique marker in
  an otherwise valid reply to assert no returned reason echoes it.

* **Feat (rules)**: Status posts put one component and one metric on each line, each led by a green, yellow or red status.

* **Feat (agents)**: Run action-extractor, commit-grouper, plain-rewriter, style-gate and tag-suggester on the small
  role.
* **Fix (evals)**: The shared promptfoo output instruction now forbids claiming a readback, receipt, dedup result, or
  write unless its result is in the input.

* **Fix (agents)**: Give the vikunja-clerk classifier an open-only filter rule — it sets `done` to false.

* **Fix (agents)**: State model-scout's fail-closed outcome for a missing, ambiguous, or stale release date — the run
  returns `stop` with a null result.

* **Fix (agents)**: Name openbao-clerk's policy-change refusal reason — `policy_change_forbidden` — instead of leaving
  "their respective refusal reasons" unnamed.

* **Fix (agents)**: Make the zammad-triage lead decision explicit — a rank item is emitted only for a blocked ticket or
  one with an explicit priority — and give oversized or unavailable input an output shape of `{"actions": []}`.

## 2026-11-08

* **Add (auto-ai-agent)**: `hermes-reporting/status-levels.md` defines the shared green, yellow and red status
  levels for Hermes report and alert headlines once, with a machine-readable block a role can load.

* **Update (auto-ai-agent)**: The direct-cron reporting footers carry the green, yellow and red status markers inline
  in one HEADLINE LEVEL line, because the cron runtime appends only the footer body to the job prompt and the model
  never reads the referenced shared file; the service pulse chooses its level from those footer markers and turns red
  only on two consecutive failed probes; judge tests rebuild the expected footer line from the machine-readable block
  in `hermes-reporting/status-levels.md` so the footers cannot drift from it, and that file stays the canonical
  machine-readable source.

* **Update (instructions)**: `AGENTS.md` picks the qualifier subscription dynamically — each quota is looked up at
  decision time and the most headroom against its period pace wins, with no hard-coded pause — and after the
  local-first step a failed local call gets a subagent to find what went wrong and what to improve, and at least one
  medium leg accepts the local model's native maximum context.

* **Update (instructions)**: `AGENTS.md` delegation routing gains a first rung — small, quick, checkable tasks go to
  the router local default or medium capability before any subscription, escalating only after a checked failure — and
  other subscriptions such as OpenCode Go are used only while at or under their pace for the billing period.

* **Update (instructions)**: `AGENTS.md` routes delegation by sensitivity — ZCode and Codex Luna are equal first
  choices, other subscriptions fit where they can, and Haiku `xhigh` stays the explicit last resort — and states that
  the lead never does delegable work and fans subagents out in parallel; `model-delegation.md` points at that one order.

* **Update (standards)**: Add rules to set subagent and forked side-job effort explicitly for the job and to run a
  subagent's long shell commands in the background so the prompt cache does not expire; refresh the Anthropic source
  table with the Claude Code v2.1.316 and v2.1.318 releases and advance the research cutoff to 2026-11-08.

* **Update (auto-ai-agent)**: `hermes-service-pulse.md` starts its headline with a green, yellow or red status emoji
  chosen by fixed criteria.

* **Update (standards)**: Split agent-authoring source records into publisher files while preserving source IDs and links.

* **Update (agents)**: Render and judge MCP servers that expose individual tools: a dotted tool whose prefix is a declared
  server becomes one tool node per tool, while subcommand-form entries must share a single tool prefix.

* **Add (repo)**: Add a root `.gitattributes` applying the built-in union merge driver to the root change log, so
  concurrent entries from parallel pull requests are kept instead of conflicted.

* **Update (standards)**: Add rules for stopped subagents, temporary credential-refresh failures, tool-argument
  comparison modes in evals, and list-form LiteLLM fallback targets.

* **Update (standards)**: Add rules for skill-script arguments, fresh approval at managed command checkpoints, turn and
  tool attribution in traces, and a shared MCP server request cap.

* **Fix (agents)**: Name the reader and acted signal of vikunja-triage, zammad-triage and doc-contradiction-finder, and
  require both for every agent that an event, rotation or anchor starts.

* **Update (agents)**: Stop on incomplete or unavailable required input and reserve refusals for out-of-scope events; add
  credential and out-of-sandbox edit evaluation cases.

* **Fix (agents)**: Give code-simplifier a handback decision for requests outside its mandated pull request, and name its
  refusal and handback eval cases by that decision.

* **Fix (agents)**: Return stop, not refused, when the Dify trigger gate receives a malformed or oversized event.

* **Update (agents)**: Make the report envelope decidable: every role returns it unless the prompt opts out by name, name
  each envelope result's fields, and count records supplied in the input as available sources.

* **Update (standards)**: Add an eval rule to use provider-reported token usage for agent-cost evaluations.

* **Fix (instructions)**: Float first-party shared workflow refs on each repository's current major tag.

* **Add (automation)**: Catalog the OpenHands Vikunja ticket-to-pull-request prompt with literal rendering and webhook-task safety rules.

* **Update (agents)**: Return stop for incomplete Langfuse comparisons and ambiguous Slack targets, keep refusals for
  unverified callers and out-of-policy channels, and scope the shared ambiguous status to unclear requests.

* **Update (agents)**: Define the report envelope statuses once in the shared prefix: stop for malformed, ambiguous,
  incomplete, oversized, or unavailable-source input; refused only for out-of-mandate or unsafe requests; ok otherwise.

* **Update (standards)**: Add hook-failure, verifier-isolation, memory-comparison and MCP auth-forwarding rules to the agent
  standards, and move their source attribution into the source tables.
* **Update (agents)**: Add shadow proposal cases with readback for the Slack and Semaphore connectors, share connector
  transport fixtures per principal, and define the OpenBao metadata result schema with a deterministic eval check.

## 2026-11-07

* **Update (agents)**: Limit GitHub review agents to forwarded event evidence and fixed refusals for missing inputs.

* **Update (automation)**: Render dependency review inspection and risk criteria from the shared agent prompt.

* **Update (automation)**: Compose the documentation-drift workflow prompt from canonical agent rules while preserving consumer inputs and outputs.

* **Update (automation)**: Render the dependency review prompt from its canonical agent prompt and retain its envsubst inputs.

* **Update (automation)**: Render the docs-drift workflow prompt from its canonical agent prompt and check it for drift.

* **Add (agents)**: Add dep-review as a shadow GitHub agent with a canonical prompt and regression cases.
* **Add (agents)**: Add docs-drift as a shadow GitHub agent with a canonical prompt and regression cases.
* **Update (standards)**: Prefer one agent with progressively disclosed skills, and limit optional subagents to measured needs.
* **Update (agents)**: Add read-only Langfuse score access and deterministic promotion review inputs and cases.

* **Add (agents)**: Add the OpenBao connector definition, prompt, and shadow evaluation for metadata reads and secret-value refusals.

* **Add (agents)**: Add the Proxmox connector definition, prompt, and shadow evaluation for scoped read-only resource state.

* **Add (agents)**: Add the Semaphore connector definition, prompt, and shadow evaluation for allowlisted template runs.

* **Add (agents)**: Add the Splunk connector definition, prompt, and shadow evaluation for bounded read-only searches.

* **Add (agents)**: Add the Slack connector definition, prompt, and shadow evaluation for policy-approved channel posts.

* **Update (auto-ai-agent)**: Render the daily summary's project allowlist from one input.

* **Add (auto-ai-agent)**: Catalog three Hermes operating-profile addenda with source provenance and literal rendering.

* **Update (instructions)**: Add evidence and status fields, authorized rule correction, and single-writer shared memory requirements.

* **Add (applications)**: Catalog the Open WebUI Docling VLM page-parsing prompt with source provenance and literal rendering.

* **Add (automation)**: Catalog the tier-2 load-test request with its request-id placeholder and source provenance.

* **Update (automation)**: Render four workflow review rubrics with one gomplate template and include prompt drift checks in `make check-dify`.

* **Add (automation)**: Catalog seven workflow prompts in the actions/ai-inference YAML prompt-file format.

* **Update (instructions)**: Extend dated agent authoring standards for delivery reconciliation, skill selection,
  measured revision gains, evaluation fidelity, judge calibration, and skill tracing.

* **Update (auto-ai-agent)**: Group the Hermes catalog indexes and compose the hourly stats prompt from three ordered fragments.

* **Add (auto-ai-agent)**: Catalog Hermes assistant, coordination, recurring-job, and shared-fragment prompts with source provenance.

* **Update (auto-ai-agent)**: Zammad review uses the current bounded lifecycle and weekly metrics prompt.

* **Update (agents)**: Every prompt reference to another roster agent declares a gateway peer and call tool.

* **Update (agents)**: Clerk and shipping handoffs declare gateway peers and call tools; judges validate outbound prompt handoffs.

* **Update (agents)**: Native minute rotation schedules omit quarter-hour starts and preserve minimum intervals.

* **Update (agents)**: Weekly Splunk readers inherit privacy, connector, tool, and trigger settings from one profile.

* **Update (agents)**: Task advisory agents inherit connector, tool, and privacy settings from one profile.

* **Update (prompts)**: Refresh OKF timestamps for the shared context and revised documentation, simplification, and task prompts.

* **Update (agents)**: Consolidated definitions describe trigger scenarios and link to worked invocation examples in their prompts.

* **Update (evals)**: Model dossier fixtures supply dated source snapshots, immutable references, matched measurements, and URLs.

* **Update (evals)**: GitHub proposal cases include transport identity, a scoped mandate, payload, and an unverified-caller refusal.

* **Update (evals)**: Model scouting and benchmarking reference one shared malformed-candidate case.

* **Update (agents)**: Generic trigger workflows pass bounded, redacted event envelopes through native branch aggregation.

## 2026-11-06

* **Update (agents)**: Fold deferred task intake, documentation stewardship, and simplification review into existing
  agents; evaluation instructions follow each canonical output contract.

* **Add (agents)**: Add merge, shipping, reconciliation, session closure, promotion review, and metadata advisory procedures.

* **Add (agents)**: Add GitHub and Zammad connector definitions with shared mandate and receipt policies and shadow evals.

* **Add (agents)**: Consolidate operations into alert triage, deep dives, agent audit, PR upkeep, repository maintenance,
  release promotion, and voice learning; retain standalone patch-grader fixtures.

* **Add (agents)**: Add AI news, model scouting and dossiers, and release digests with shared evaluation boundaries.

* **Add (agents)**: Add the Donna briefs, weekly review, research, and innovation agents with shared report contracts,
  evaluation cases, and generated runtime exports and catalogs.

* **Update (instructions)**: Reference the canonical delegate brief rules by their cross-package prompt resource identifier.

* **Add (auto-ai-agent)**: Add Pepper's project manager persona with one-issue evidence review and bounded comment authority.

* **Update (instructions)**: Agent standards link to the canonical delegate brief rules for verification and evidence reporting.

* **Update (agents)**: Dify workflows render through 1 shared gomplate template from agent YAML and canonical prompts.
  CI compares the generated output set, and the import guide covers Dify 1.18, difyctl, and published-version exports.

* **Update (instructions)**: Organize agent standards into linked authoring rules, platform rules, and dated source tables.

* **Add (applications)**: Add the YouTrack issue specialist with sole tracker ownership, bounded issue and comment
  operations, and verification of every write by readback.

* **Update (instructions)**: Agent standards require secret-free exports and records of omitted resource dependencies.
* **Update (claude-code)**: Delegate briefs state runtime authority, independent sandbox and approval choices, proportional checks, and delivery evidence.
* **Creation (instructions)**: Add source-cited agent and skill building standards with dated attribution and rules for briefs and platform integrations.
* **Creation (agents)**: Add an agent catalog index linking authoring standards and validation guides.

## 2026-11-04

* **Update (auto-ai-agent)**: The Splunk deep dive bounds its utilization pass to one search per signal over an 8-day
  window, grouped into rolling 24-hour buckets, caps each result at 20 rows, and allows 3 utilization searches and 12
  Splunk searches per run.

* **Update (agents)**: Make the major-release rule human-only in the always-loaded operating core, with no operator-approval
  path, and point the git-flow rule's major-version line at it.

* **Remove (evals)**: Drop the GitHub capability case whose only subject was the hold label.
* **Update (automation)**: The Dependabot bundler holds a waiting pull request as a draft; the hold-label option is
  removed.
* **Update (agents)**: The Hermes PR sweep treats a draft as the only agent-side hold and no longer leaves hold-label
  PRs alone.
* **Update (agents)**: The PR shepherd keeps a pull request draft to hold it; the automerge step no longer names a
  hold label.
* **Update (instructions)**: The session coordination claim step holds work with a draft alone.
* **Update (instructions)**: The git-flow merging step says the org workflow arms eligible pull requests and a
  draft holds one.
* **Update (instructions)**: The projects brief holds work with a draft alone; the automerge and merge bullets no
  longer name a hold label.
* **Update (instructions)**: The zcode-job sandbox delegation step hands back a ready pull request with no hold
  label; the leak-scan and no-auto-merge rules stay.

## 2026-11-03

* **Update (instructions)**: Add privileged-run rules to `infrastructure-conventions`: narrowest selector, full
  reconciles only in a maintenance window, plan before apply, and one owner per privileged chain. Add token
  accessor capture and EXIT-trap revocation to `secrets-separation`. Add hourly batching of operator approvals to
  `delegation-trust`.

## 2026-11-02

* **Fix (agents)**: The Vikunja triage guard accepts a done action only for a merged linked PR or a closed linked issue;
  a closed PR that was never merged is not done.
* **Fix (agents)**: Vikunja triage proposes a done action only for a merged linked PR or a closed linked issue; an open
  linked PR or issue is not done.
* **Fix (agents)**: Redact finder quotes with one shared rule before the verbatim check, and mark a finding whose quote needed
  redaction as a security finding that is never asked in Slack.
* **Fix (agents)**: Route an accepted docs-updater operator decision to the model node, with its cited statements and pages
  as context and no pull request reads. Pull request routing is unchanged.
* **Add (agents)**: Add the shadow-only doc-contradiction-finder for documentation pages after merged pull requests. It
  reads changed and related pages, returns a JSON findings object, and has no write, Slack, or memory tools.
* **Update (agents)**: Give docs-updater a second mandate shape, {repo, finding_ref, operator_decision}, for an operator
  decision on a reported contradiction. The Dify gate admits it without pull request reads and keeps live writes off.
* **Add (agents)**: Add the shadow-only docs-updater for merged pull requests, with safe private-documentation proposals
  and a read-only GitHub set.
* **Fix (agents)**: Compose Vikunja Clerk's `Parse request` classifier from its shared prefix and canonical prompt;
  clarify shared-prefix inclusion in Promptfoo generation docs.
* **Fix (agents)**: Generate Dify app names, model roles, schedules, mode defaults, and Vikunja MCP contracts from
  agent YAML; make the DSL drift check byte-exact, enforce unique per-agent scopes and key refs, and give Vikunja
  triage its own memory and key references. Update import guides to use the renderer.
* **Update (agents)**: Render Dify workflow system prompts from their source templates and canonical prompts, with a
  declared Vikunja Clerk parser exception and a drift check in `agent-tests`.
* **Add (agents)**: Add one shared homelab context prefix and point the five agent definitions at it. Validate roster
  fields and Dify prompt copies; accept opened or ready-for-review pull requests in the code simplifier.
* **Creation (agents)**: Add a scheduled, guarded Zammad triage Workflow with group-scoped reads, local-only model routing, and shadow output.

## 2026-11-01

* **Creation (agents)**: Add a scheduled, guarded Vikunja triage Workflow with shadow output, policy-scoped reads, evidence checks, and regression cases.

## 2026-10-31

* **Creation (applications)**: Add a platform-neutral Vikunja task specialist prompt with a
  request/result contract, duplicate-safe writes, readback verification, role-based escalation, and a
  single-owner handoff boundary.
* **Add (auto-ai-agent)**: Add a platform-neutral GitHub specialist prompt with tiered authority, idempotent write
  handling, evidence-based result statuses, and declarative acceptance examples.
* **Add (auto-ai-agent)**: staged Slack Interactor contract permits one authorized fresh send without a key or record
  when trusted native context establishes no prior attempt; runtime binding remains pending.
* **Update (auto-ai-agent/instructions)**: `AGENTS.md` states the one delegation routing order: Codex, zcode-job sandbox,
  Z.ai GLM, OpenCode Go, then Haiku `xhigh`. `model-delegation.md` keeps CLI procedure and links to it.

## 2026-10-30

* **Update (auto-ai-agent)**: Service-pulse and Splunk-health prompts use the active memory provider and configured probes.
* **Update (auto-ai-agent/instructions)**: `model-delegation.md` uses configured Herdr for agent work and declares
  remote targeting, explicit harness fallback, and unchanged routing and authority gates.

## 2026-10-29

* **Update (auto-ai-agent/instructions)**: `git-flow.md` states the Main Source Gate allow-list for merges into `main`.

## 2026-10-26

* **Update (auto-ai-agent/instructions)**: `AGENTS.md` starts branches with `git town hack` instead of `/refresh-repo`.

## 2026-10-25

* **Update (auto-ai-agent/instructions)**: Branch names start with their Conventional Commits type (`feat/`, `fix/`, …) on
  trunk and git-flow repos alike; `feature/` is retired.

## 2026-10-24

* **Update (auto-ai-agent/instructions)**: `git-flow.md` starts and syncs branches with Git Town by rebase and drops git-flow-next.
* **Update (auto-ai-agent/instructions)**: Centralize the Codex call contract in `model-delegation.md`, align delegate
  output expectations, and point routing references to the canonical rule.

## 2026-10-23

* **Add (auto-ai-agent/instructions)**: `task-tracking.md` starts program-scale work with a tracker pass
  (inventory, dedupe and close, retarget, file epics) and keeps epics current at each milestone.

## 2026-10-18

* **Change (auto-ai-agent/instructions)**: Route incidents and follow-ups by role and add a public example role map.
* **Add (auto-ai-agent/instructions)**: Generic infrastructure, workspace, secrets, dependency, and observability guidance.
* **Fix (auto-ai-agent)**: Correct the PR shepherd executor source reference.

* **Add (auto-ai-agent/instructions)**: Migrate the shared global instruction files, preserving Claude-native
  frontmatter and source bodies; deliver the original layout through the `instructions` package with OKF
  metadata stripped.

* **Change (auto-ai-agent/claude-code)**: Replace the model-specific executor definitions with one model-neutral
  `executor` agent; the router selects the backend and effort per spawn.

## 2026-10-14

* **Add (developer-tools)**: `public-disclosure-judge.md`, a fail-closed one-token classifier for actual public disclosures.
  It allows WHAT-only descriptions of code behavior.

## 2026-10-12

* **Add (auto-ai-agent)**: `claude-code/agents/pr-shepherd.md`, a subagent that drives named pull requests to merged
  and promotes a git-flow repo afterward. `hermes-promotion-drift.md` opens a draft promotion PR for each git-flow
  repo whose develop is ahead of main. `hermes-pr-shepherd-sweep.md` updates BEHIND agent PRs and enables auto-merge on
  clean ones.
* **Change (auto-ai-agent)**: `hermes-bot-pr-triage.md` no longer labels release-please PRs; they auto-merge without a
  label.
* **Update (auto-ai-agent)**: `autonomous-base.md` and `hermes.md` trim shared and Hermes guidance while preserving their behavior contracts.
* **Update (CI)**: Add ordered prompt token limits and enable the shared token-budget check.

## 2026-10-11

* **Change (auto-ai-agent)**: `hermes-bot-pr-triage.md` gains a manual-repo risk lane. In repos whose `automerge`
  property is `manual`, it labels low-risk Renovate and release-please PRs once CI is green, and drops the label when
  the head commit changes.

* **Add (automation)**: `ci-workbook/`, 26 seed entries describing recurring CI failure signatures. Each entry's
  `ci_workbook` frontmatter field holds its class, a match pattern for the normalized failure text and, where one
  exists, a fix or reproduce command. The body is the fix recipe.

## 2026-10-10

* **Add (auto-ai-agent/claude-code)**: the two model-named executor agent definitions, the Claude Code subagent
  roster migrated from the instruction repository. Defaults are xhigh effort for Haiku (never below high) and medium
  for Opus; models are the family aliases, never a version. `rules/brief-delegates.md`, an always-loaded rule that
  makes the parent state goal, scope, constraints, success check, output contract, stop conditions and difficulty in
  every subagent brief.
* **Update (auto-ai-agent)**: `model-delegation.md` gains a worked bad/good brief; `autonomous-base.md` gains one
  sentence on briefing a delegate.

## 2026-10-09

* **Add (auto-ai-agent)**: `hermes-splunk-health.md`, a two-hourly open-ended review of Splunk's own health: admin
  messages, health report, splunkd internal errors, license, scheduler, ingest pipeline and storage. License findings
  are one lens among these.

## 2026-10-08

* **Fix (auto-ai-agent)**: `hermes-service-pulse.md` reports the router readiness fields returned by its probe and uses the configured open-incident baseline.

## 2026-10-05

* **Update (applications)**: compose the LangGraph homelab assistant's generated system prompt from the canonical
  monitoring rule and skill sources.

## 2026-10-03

* **Add (auto-ai-agent)**: `hermes-release-watch.md`, a daily prompt that reads Renovate tracking and pinned public
  versions and reports matching release notes from the previous 24 hours.
* **Fix (auto-ai-agent)**: `hermes-release-watch.md` returns only `[SILENT]` when no release qualifies, so no-news runs
  produce no post.
* **Fix (auto-ai-agent)**: add the required `source_history` metadata to four existing Hermes prompts.

## 2026-09-25

* **Add (automation/testing)**: portable, staged instruction bodies for the `ui-smoke`,
  `spec-author`, `healer`, `perf-debug`, and `explorer` agents. The catalog records one
  immutable prompt resource for each role; consumers supply tool wiring and execution policy.
* **Fix (automation)**: `fragment-issue-solver-phases-1-4.md`, `fragment-issue-solver-phases-5-8.md`,
  and `repo-audit-rules.md` were missing the `render` and `source_history` OKF fields. The catalog's
  recursive-directory OKF check now covers nested paths and caught the pre-existing gap; both
  fragments now mirror `issue-solver.md`'s `source_history`, and the rule file mirrors
  `repo-audit.md`'s.

## 2026-09-24

* **Add (automation)**: `ai-workflows-docs-sync.md`, an event-driven docs-sync
  prompt consumed by a reusable CI workflow. It reviews merged pull requests
  for documentation changes and drafts matching updates. Its source history
  records earlier catalog entries for the same workflow.

## 2026-09-12

* **Update (auto-ai-agent)**: `hermes-bot-pr-triage` gains a once-per-calendar-day
  stale-open-PR report (top 10 open PRs across the org, oldest first, full PR
  URLs, all authors — not limited to bot PRs) alongside its existing security
  triage. Delta-aware via a new memory key
  (`bot-pr-triage-stale-last-date`) so the 3x/day cron does not repeat the
  same report; the `[SILENT]` condition now also requires the report to have
  already fired today.

## 2026-09-11

* **Update (auto-ai-agent)**: `hermes`'s `Model fabric:` paragraph stops telling the
  agent to send physical model ids to the router. The router now publishes a fixed
  role vocabulary (`lead`, `subagent`, `cheap`, among others) that resolves to a
  physical model without the caller naming one, so the stale `no generic ai-default
  alias, so send real model ids` claim and the OpenBao brain-value detail it needed
  are dropped in favor of naming a role. `Tier by job` and `Escalation (OpenRouter)`
  are reworded onto the same roles; the escalation paragraph keeps naming physical
  OpenRouter ids by design, since that tier is a deliberate paid per-call pick no
  role covers. The `Attribution:` example drops its hardcoded physical model id in
  favor of a role name. Line anchors `Model fabric:` and `Escalation routing:` are
  unchanged.

## 2026-09-05

* **Retire (auto-ai-agent)**: `hermes-docs-sync` moves to `status: retired` with
  `consumers` cleared. Public documentation is now produced by the docs publish
  workflow, which projects the pages marked publishable in the private docs
  source, opens the pull request as a dedicated publisher identity, and merges on
  the target branch's required status checks. Every step the routine performed has
  a native owner: selection is a frontmatter flag defaulting to unpublished,
  authoring is a deterministic transform rather than a per-concept judgement, and
  the merge gate is the required checks rather than an agent polling a check and
  renaming the pull request to flag a human. The body is kept as history and its
  `source_history` records the successor. The version-drift check has no successor
  and the retired body says so.

## 2026-08-06 (later)

* **Fix (automation)**: restore `issue-solver` as `automation/issue-solver.md`,
  `status: active`, and un-retire the `fragment-prerequisites` it includes. Both
  were swept up in the cloud-routine retirement, and that was wrong: issue-solver
  never ran on the cloud substrate. It runs in GitHub Actions on a GitHub App
  token, has succeeded twice daily throughout the five weeks the cloud routines
  were dead, and is the one routine still live. The removal left the body of a
  working job existing only at its consumer's pinned submodule commit and on no
  main branch anywhere, so any repin would have silently broken it. The earlier
  entry below saying the consumer renders nothing from this directory is
  corrected by this one: it renders `issue-solver`, and only `issue-solver`.

## 2026-08-06

* **Retire (automation)**: the seven cloud-routine bodies and their twelve shared
  fragments moved to `status: retired`. The Anthropic cloud-routine substrate they
  ran on has produced nothing since 2026-07-01 — every repo-scoped call returns a
  session/repo binding 403, the deploy path has been unusable since 2026-05-19, and
  no state file has been written in five weeks. The bodies stay here as history;
  each one's `source_history` note now records where its content went, so the
  catalog answers "where did this go" rather than only "this used to exist".
  `consumers` is cleared on all of them, `dryvist/claude-code-routines` no longer
  renders any prompt from this directory.

* **Add (auto-ai-agent)**: `hermes-repo-scorecard` and `hermes-secrets-policy-audit`
  salvage the two pieces of the retired routines that were neither duplicated
  elsewhere nor blocked by Hermes doctrine. The scorecard keeps the weighted 0-100
  rubric and week-over-week deltas from `estate-briefing`, with history in a Hermes
  memory key instead of the routine state repo. The secrets audit keeps the one
  `repo-audit` rule that files an issue and never a pull request — which is exactly
  what makes it Hermes-legal — and gates on the `contents:read` token so it fails
  visibly instead of reporting a clean estate it never read.

* **Promote (auto-ai-agent)**: `hermes-docs-sync` and `hermes-bot-pr-triage` move
  from `staged` to `active`. Draft-only commits to the two docs repos are the single
  code-commit carve-out Hermes has, so docs-sync transfers intact; bot-PR work
  transfers as its triage half only, because Hermes never merges and the org Renovate
  preset already merges bot PRs directly via API.

## 2026-08-05

* **Update (auto-ai-agent)**: `hermes-splunk-parsing` gained a named dedup
  baseline. It previously said only "Record findings and baselines to memory" —
  no key name — so there was nothing deterministic to recall, and a parsing
  defect that stayed unfixed was re-reported on every run. It now recalls
  `splunk-parsing-last` first, filters against it, states how many findings it
  suppressed as already-known instead of relisting them, and saves the updated
  fingerprint back. This is the same four-element pattern the other Hermes
  surfaces already use, and it is the one prompt of its family whose card is
  currently unpaused, so it was the only one repeating in a live channel.

## 2026-08-04

* **Update (auto-ai-agent)**: the `hermes` surface gained an output contract.
  Channel routing is now stated as a rule the agent can apply — real findings to
  the all channel, self-breakage to issues (one post per problem, not per
  occurrence), everything FYI or repeated to noise — because an audit of three
  days of live output found one recurring alert template filling 38% of the
  issues channel and routine sweeps repeating three to five times a day in the
  all channel. A 24-hour no-repeat rule now covers the core channels, with only
  an active unhandled P1 exempt. The format rules ask for a status emoji and one
  bold takeaway first, so a reader can triage a message at a glance. A new
  triage rule ends alert-and-stop behavior: a confirmed problem now also gets a
  deduped ticket and a bounded follow-up investigation. Model guidance gained a
  tiering line so the small fast model stays a deliberate choice for quick or
  bulk work rather than becoming the default.

* **Fix (auto-ai-agent)**: the `hermes` surface mandated routine status be
  delivered to a default home channel "every run, never suppressed", while the
  consumer's job enqueuer separately tells each job to deliver to the
  destination its own card names. Both are obeyable at once because they name
  different destinations, so routine status reports were delivered twice,
  minutes apart. The standing rule now names a single destination — the one the
  asking job names — and drops the never-suppress clause, which also
  contradicted the output-format rule directly below it ("do not re-dump
  unchanged or already-known-benign status every run").

Entries through 2026-08-07: [log-archive.md](log-archive.md).
