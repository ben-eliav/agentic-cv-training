---
name: address-pr-review
description: Address feedback on an existing pull request in this repository. Use when asked to fix, answer, or follow up on submitted reviews, file and line comments, or PR conversation comments. Find the same issue elsewhere in the repo, make focused commits, and reply to comments that still need an answer with the relevant commit links.
---

# Address PR Review

## Read the whole review

1. Identify the PR, the reviewers or feedback in scope, and the branch in the PR's head repository. Start from its current head and preserve changes already there.
2. Fetch the full PR conversation, all submitted review bodies, and all file-level and line-level review threads, including replies. Follow pagination. Include outdated and resolved threads when checking whether feedback was handled. Read the original diff context when the current line has moved.
3. Keep a checklist with each in-scope comment's permalink, the request or question, and the planned fix or answer. Count follow-ups and positive feedback the reviewer wants preserved. A submitted review can have requests of its own. Follow the scope in the user's request when selecting feedback.

## Fix the underlying issue

1. Restate what each comment asks you to change. Search the repo for other places where the same issue occurs. Check the relevant callers, docs, links, examples, and tests. Apply the same fix wherever the concern holds and preserve what the reviewer asked to keep.
2. Make a focused commit that addresses the comment's direct request. If the investigation finds
   a broader instance of the same problem that warrants a fix, make that change in a separate
   follow-up commit so the reviewer can inspect each change independently. Follow an explicit
   request for a different commit count or grouping.
3. Run checks that exercise the changed behavior and inspect the final diff. Push to the existing PR's head branch without rewriting its history. Check that the intended commits are visible on the PR before posting replies.

## Reply to comments that still need an answer

1. Skip comments marked `Answered by Codex` or with an equivalent agent sign-off, and comments that already have a reply with such a marker. Check each comment individually so a new follow-up remains eligible. Reply to eligible file and line comments in their threads. For a follow-up in a thread, reply there and link to that specific comment if GitHub only allows replies to the thread's first comment. For a submitted review body or a PR conversation comment, post a conversation reply that links to the original.
2. Say what changed and where else you applied the fix. Link the relevant abbreviated commit hash to its full commit URL. If the comment asks a question, answer it directly. If something remains open, explain what you verified and what is still needed. End each reply with **Answered by Codex**, including when posting through the user's account.
3. Re-read the PR discussion to verify that every checklist item that needed a reply has a visible answer. Before retrying a failed post, check whether GitHub already received it. Leave thread resolution and merging to the reviewer unless the user requests them.
