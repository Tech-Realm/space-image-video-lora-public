# Evidence: prepare-lora-image-dataset

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check prepare-lora-image-dataset`.

## Checks

```yaml
checks:
  - name: dataset-good
    description: "12 synthetic 512x640 PNGs with captions"
    run: "W=$(mktemp -d); python3 $LP_PACK_DIR/code/make_dataset.py $W good >/dev/null && python3 $LP_PACK_DIR/code/check_dataset.py $W --trigger zxq"
    expect_regex: "12 images, 0 problems"
  - name: dataset-bad-caught
    description: "missing caption, missing trigger, small image, duplicate all reported"
    run: "W=$(mktemp -d); python3 $LP_PACK_DIR/code/make_dataset.py $W bad >/dev/null; python3 $LP_PACK_DIR/code/check_dataset.py $W --trigger zxq; test $? -eq 1 && echo CAUGHT"
    expect_regex: "no caption[\\s\\S]*lacks trigger[\\s\\S]*below 512[\\s\\S]*duplicate[\\s\\S]*CAUGHT"
rubric:
  - "Output matches spec/SPEC.md Goal."
```

## Version 0.1.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:28:40 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.6 |
| 2026-12-04T10:13:33 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.47 |
| 2026-12-04T17:59:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 1.17 |
| 2026-12-04T17:59:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 1.99 |
| 2026-12-04T17:59:15 | python-stdlib | default | darwin-a8f040c2 | PASS | 1.3 |
| 2026-12-04T18:11:12 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.67 |
| 2026-12-04T18:11:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.65 |
| 2026-12-04T18:11:14 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.94 |

