---
name: to-spec
description: "用户明确要求将当前项目的讨论定稿为本地 SPEC.md 时使用。"
disable-model-invocation: true
---

Use only the requested topic and accessible conversation. Read the project's existing SPEC.md first. Respect explicit scope, latest confirmed decisions, vocabulary and ADRs. Preserve manual notes. Flag conflicting or missing information and separate proposals from confirmed requirements. Do not interview, invent decisions, publish issues, or start implementation.

Create or update SPEC.md at the requested project root in the user's language. Include measurable acceptance examples and the smallest useful testing boundaries. Keep the sections below proportionate. List open questions. Report the path and stop.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A concise, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

Keep only stories supported by the conversation.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>
