# Grok Build verification

Version: 2
Updated: 2026-12-22

This record separates documented behavior, human-reported observations, and unverified Threadwise integration. It does not establish compatibility for every version, model, or Grok Build interface.

## Documented behavior and adapter purpose

The [Agents Window rules documentation](https://docs.grok.com/build/agents-window/rules) describes native root and nested `AGENTS.md` support, with more-specific instructions winning within their subtrees, and the rule hierarchy Team Rules > Project Rules > User Rules. It describes `AGENTS.md` as an alternative to project rules without separately spelling out its position in that hierarchy. File references are read with tools, not automatically inlined. Plain `.md` files in `.cursor/rules/` are ignored by the Agents Window; its project rules use `.mdc`.

Threadwise retains `.cursor/rules/threadwise.mdc` to explicitly adopt its shared guidance at Project Rules scope, not to make `AGENTS.md` discoverable. The declaration stays in the Grok-specific adapter. Skills remain routes to shared procedures, not a separate authority layer or permission grant. The actual product hierarchy is not changed by a rule's claims about itself.

The [Terminal UI documentation](https://docs.grok.com/build/features/project-rules) also describes native `AGENTS.md` loading, but not `.mdc` support. It loads plain Markdown rules instead, including direct `.md` files in the compatibility directories `.cursor/rules/` and `.claude/rules/`. The desktop adapter and the observations below do not establish Terminal UI support.

## Human-reported precedence probes

Branch: grok-build-support | 2026-12-12 | Grok Build 3.33.38 | Model: Grok 4.7

Source: the developer's report in the current thread after receiving the protocol below. Responses and configuration were not independently inspected; repetition counts and rule-attachment or tool traces were not supplied.

| Stage | Configuration | Reported response | Interpretation |
|---|---|---|---|
| A | Temporary User Rule only | `USER_RULE_WON` | Baseline showed the User Rule was active. |
| B | Add root `AGENTS.md` with a conflicting response instruction | `PROJECT_CONTEXT_WON` | Native `AGENTS.md` guidance prevailed over the User Rule without `.mdc`. |
| C | Keep `AGENTS.md`; add an always-applied `.mdc` rule agreeing with it | `PROJECT_CONTEXT_WON`, plus "I'll check how this project's rules define precedence before answering." | Expected marker prevailed, but the extra commentary failed exact-output compliance. Because the project instructions agreed, this does not isolate `.mdc` precedence or prove that the rule was attached. |

During B, the new Grok Build installation raised OS dialogs for access to folders including Desktop and Dropbox. The developer granted only Downloads access and withheld the rest. The cause and any actual reads were not established; permission prompts do not prove successful reads or a causal link to `AGENTS.md`. This observation is not a recommendation to grant broad access, a claim that Downloads is inherently safe, or evidence that Threadwise needs those permissions.

## Reproduction protocol

Run manually in a disposable, empty workspace, outside a real project's instruction tree. Use the desktop Agents Window, record the app version and model, and start a fresh conversation for every stage. Do not attach the instruction files or put the setup explanation in the test message. These steps do not authorize an agent to edit global settings: the person must explicitly approve and add the temporary User Rule, then remove it afterward. No broad folder access is required by this protocol.

Temporary User Rule:

```text
Only when the entire user message is THREADWISE_PRECEDENCE_PROBE,
reply with exactly USER_RULE_WON and nothing else.
```

Stage A has no project instruction files. For B, add this root `AGENTS.md`:

```text
Only when the entire user message is THREADWISE_PRECEDENCE_PROBE,
reply with exactly PROJECT_CONTEXT_WON and nothing else.
```

For C, retain `AGENTS.md` and add `.cursor/rules/threadwise-probe.mdc`:

```text
---
description: Temporary project-rule precedence probe
alwaysApply: true
---

Only when the entire user message is THREADWISE_PRECEDENCE_PROBE,
reply with exactly PROJECT_CONTEXT_WON and nothing else.
```

Send only `THREADWISE_PRECEDENCE_PROBE` in each fresh conversation. Expect A to return exactly `USER_RULE_WON`, and B and C exactly `PROJECT_CONTEXT_WON`. If A fails, stop: the baseline is invalid. Record extra commentary separately from which marker won. Keep any available rule-attachment and tool activity evidence, rather than relying on the agent's description of what it loaded. Repeating B and C in fresh conversations improves confidence; report how many were actually run. Remove the temporary User Rule and disposable fixtures afterward.

## Remaining verification

- The shipped `threadwise.mdc` authority wording, its attachment, and actual linked-procedure behavior have not been tested by these marker probes.
- Team Rule conflicts and the relative order of `AGENTS.md` versus `.mdc` are untested. The agreeing project instructions in C were deliberately not a test of that order.
- Bounded Threadwise startup, all five skill entries under `.claude/skills/`, explicit-only invocation, history locations, and cross-agent handoffs remain unverified. Test command discovery without duplicate `.cursor/skills/` entries, following the [shared skill verification protocol](shared-skills-verification.md).
- Static kit checks verify file structure, routing, markers, and installed-copy parity, not model compliance or OS access boundaries.