# Monthly feed contract

This is the established Betty's table / Daily Fuel V5 data format. The feed path is `meals/YYYY-MM.json`. Each file is UTF-8 JSON, a top-level array (including an empty array), one object per meal packet. It is not a single meal object or a daily-total object.

Synthetic example (not a real user's data):
```json
[
  {
    "schema": "daily-fuel.meal.v1",
    "import_id": "sample-20260115-lunch-01",
    "date": "2026-01-15",
    "meal": "午餐",
    "items": [
      {
        "name": "示例食品",
        "portion": "100g，示例标签份量",
        "k": 200,
        "p": 10,
        "c": 22,
        "f": 8,
        "note": "示例数据，不用于实际营养估算"
      }
    ]
  }
]
```

- `schema`: exact literal `daily-fuel.meal.v1`.
- `import_id`: 8–100 ASCII letters, digits, underscores or dashes; stable per event. Unique across different packets. Prefer a date, meal and unique event suffix.
- `date`: real calendar date, YYYY-MM-DD, matching the month of the file; no future dates. The existing installation uses Asia/Shanghai.
- `meal`: 早餐 / 午餐 / 晚餐 / 加餐. Map afternoon tea, pre-run snack and late-night snack to 加餐 unless the user says otherwise.
- `items`: 1–30 item objects; nonblank name, descriptive portion, and numeric finite nonnegative `k` (kcal), `p`, `c`, `f` (grams); each ≤100000 to match current client validators. Optional text `note`. Do not use null or strings in nutrient fields. Keep fractional values; client display may round. Do not add a subtotal item alongside its components.
- An ingredient supplement reported later can be a separate uniquely identified packet when it adds only an unrecorded ingredient; never repeat the original meal. For an actual correction, use the original packet identity and verify the clients' review behavior; older local copies can cause same-ID conflicts and must be reconciled, not silently added.

## Safe update

1. Get repository access and branch from the authorized connector; verify privacy for new setup. Read month file text + current blob SHA. Confirm it's the expected array, not an error response or stale cache.
2. Validate the new packet and existing array. Inspect same ID and same-date/meal matches. If using the helper, run:

```sh
python3 scripts/meal_packet.py validate current.json --month YYYY-MM
python3 scripts/meal_packet.py append current.json new-packet.json --month YYYY-MM --out candidate.json
```

The candidate is a local file only; no network write happens. The helper refuses repeated IDs or exact meal signatures and prompts the agent to explicitly review overlaps by exiting nonzero. If a same-food repeat is confirmed as distinct, use `--confirmed-distinct` for ambiguous name overlaps only; exact duplicates remain blocked (resolve manually with the user and client duplicate semantics). If an existing packet is being corrected, create an explicitly reviewed candidate with only the targeted item changed and validate it. No blanket dedup/deletion.
3. Compare candidate against the fetched array. Exactly the requested event should be added or corrected. Tool calls that replace files require a SHA; pass current blob SHA, not a commit SHA. Create only when the monthly path is truly absent. A 404 can also mean insufficient access, so confirm authenticated repository access before treating as a new month. Resolve races by reading again; never force.
4. Verify the write receipt and report that the clients will read the updated feed. If both show different totals, compare packet counts, same-date meal contents and explicit pending conflicts; don't fabricate a total by summing both devices.

## Local fallback

If cloud is unavailable, an already configured local import workflow can use the same single-packet JSON (or an array where importer permits). Never report this as cloud sync. Keep pending records idempotent by retaining their import IDs when cloud returns. No automatic deletion of user data.
