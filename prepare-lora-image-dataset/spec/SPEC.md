# prepare-lora-image-dataset

## Goal

A folder of 15-40 images with matching .txt captions that all contain a rare trigger word, ready for any LoRA trainer.

## Steps

1. Collect 15-40 varied images of the subject/style (angles, light, backgrounds) that we have rights to.
2. Crop/resize so the short side is >= 512 (1024 for SDXL/FLUX quality).
3. Pick a rare trigger token (e.g. zxq) and caption each image: trigger + what changes (pose, setting).
4. `python3 code/check_dataset.py dataset --trigger zxq` until 0 problems.

## Edge cases

- Style LoRA: caption the content, not the style.
- Near-duplicates (same shot, tiny crop) are not caught: remove by eye.

## Don'ts

- Don't use scraped photos of real people without consent.
- Don't use a common word as the trigger.
