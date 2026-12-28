---
name: bettys-table
description: "Record meals from conversational text, photos, portion corrections, and nutrition labels; estimate energy and protein/carbohydrate/fat, write verified records to a private GitHub monthly meal feed, and keep Betty's table macOS and iPhone Scriptable widgets in sync. Use for 日常记餐、饮食记录、营养估算、加餐补录、核对重复记录、同步失败、刷新频率, or when setting up or rebuilding this cross-device food log for another user."
---

# Betty's table

Maintain a neutral, evidence-aware food diary with one private cloud feed. Separate recording food from assessing health; never turn logging into a calorie restriction, compensatory exercise, or weight-loss prescription.

## 1. Resolve the workflow and destination

- For the existing installation, resolve the connected GitHub account and the previously authorized private meal repository from the user's project context. Confirm the exact owner/repository, branch, timezone and existing schema. Do not select an unrelated account or create a public feed.
- For a new installation or rebuilding the clients, read [client setup](references/client-setup.md). Configure the user's own private repository, timezone and private chat shortcut; never reuse another user's configuration.
- If the user only asks about a product or app setting, answer without writing a meal. A message that reports food eaten in an established logging workflow authorizes that specific record, not sharing, changing permissions, or altering other records.

## 2. Estimate the reported food

1. Identify the meal type and local date (use the user's configured timezone, never the UTC date alone). Use their text to ground the actual food, portion, brand, preparation and whether weight is cooked/raw, edible or includes bones.
2. Combine photo and text as evidence, not independent meals. Follow corrections to the current meal. Do not log purchases, potential meals, a previous day's food, or unconfirmed items merely visible in a photo.
3. Prefer the supplied nutrition label or previously verified label for the exact product and serving. If lookup is needed, search for official brand nutrition data or a reliable composition database; verify variant, units and serving size. If unavailable, use a transparent generic estimate and state assumptions. Convert kJ to kcal by dividing by 4.184. Scale each nutrient independently by actual portion / labeled portion.
4. Ask one concise question only if ambiguity materially changes the record (e.g., a whole roll vs one slice). Otherwise give a reasonable estimate/range and record a representative value, labeling it approximate. Include oil, sauces, drinks when actually reported; do not invent them. Never encode unknown nutrition as zero. Only use zero when the evidence supports it.
5. Track kcal and grams of protein, carbohydrate and fat. Keep the rationale and provenance in `portion` and optional `note`. Do not imply that a photograph or generic food entry is official nutrition data. Keep output concise and avoid unsolicited dieting advice.

## 3. Write and verify the record

Read [data protocol](references/data-protocol.md) before any cloud change. Use the connected GitHub tool for file access when available.

- Read the existing `meals/YYYY-MM.json` from the authorized repository and branch, including its current blob SHA. Preserve unrelated packets. If it is genuinely a new month with no file, create a new array only after confirming repository access.
- Assign a stable unique `import_id` for the eating event. Use a new ID only for a genuinely additional event. On correction, identify the original item/packet; preserve its identity and all unaffected items. If whether it is a correction or an additional portion is unclear, ask.
- Validate packet and monthly structure and check exact duplicates and ambiguous same-meal overlaps. Use `scripts/meal_packet.py` for deterministic checks and a safe append candidate when local execution is available. The script never contacts GitHub. Do not silently remove, replace or merge a merely similar meal.
- Update the file using its current blob SHA (or create only when absent). If a conflict occurs, reread and reconcile before a bounded retry. Do not overwrite with a stale full-month file or force-push. Never write to a public repository or expose any token.
- Treat a successful create/update receipt as cloud-write confirmation; optionally read back to verify. Report device display as pending until its next successful refresh, not already updated. If blocked, say explicitly the item is unsynced; do not claim success.

## 4. Reply and synchronize

Use the user's language. Show the meal/date, food and actual portion, estimated kcal/P/C/F, relevant assumptions or label source, and confirmed cloud status. Show daily totals only when requested or genuinely useful and when the day's records have been verified; distinguish incomplete records from actual intake. Never interpret reference bars as maximums or exercise as a reason to subtract the food recorded.

For device mismatch, connection, manual refresh, or setup questions, consult [client setup](references/client-setup.md). Validate today's date, compare the same feed, inspect duplicates and cached/offline state, use explicit reversible reconciliation rather than deleting old entries. Existing clients can lag despite a successful cloud write.

## 5. Privacy and safety

Keep food records private. Store tokens only through the appropriate device Keychain/authorized credential mechanism; use least privilege (clients read only). Do not ask for tokens, passwords or private chat links in a public message or commit them. Do not copy a real person's records, account identifiers, chat ID, health data, or credentials into reusable skill examples. If a user reports concerning allergy symptoms or another health issue, address that separately using appropriate safety guidance; do not diagnose from a food photo.
