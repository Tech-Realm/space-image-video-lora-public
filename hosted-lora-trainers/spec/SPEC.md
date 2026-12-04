# hosted-lora-trainers

## Goal

LoRA weights from a hosted trainer, started only with a checked dataset and a known price.

## Steps

1. Dataset passes code/check_dataset.py.
2. Zip it (images + .txt).
4. Start via the provider API with `lp run` (key from the vault); download the .safetensors.

## Edge cases

- Hosted FLUX dev LoRAs inherit the FLUX.1 [dev] license.

## Don'ts

- Don't upload client photos to a third party without the client's OK.
