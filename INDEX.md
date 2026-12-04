<!-- lp:generated:start -->
# Image & video LoRA training (public packs): pack index

Space `image-video-lora-public` · category ai-training · visibility public-approved · owner waleed

## ai-training

### hosted-lora-trainers 0.1.0

Train a FLUX LoRA on a hosted trainer (fal, Replicate) when no GPU is free: zip the checked dataset, start the job, download the weights. Paid per run.

Goal: LoRA weights from a hosted trainer, started only with a checked dataset and a known price.

- path: `hosted-lora-trainers/`
- keys: FAL_KEY, REPLICATE_API_TOKEN
- tools: python3, curl
- tested with: claude-opus-5-5
- checks: L1 executed · 1/2 via own-gpu-first · reliability 1/3

### prepare-lora-image-dataset 0.1.0

Get an image LoRA dataset ready before paying for GPU time: every image captioned with the trigger word, minimum size met, duplicates removed. Stdlib checker reads PNG, JPEG and WebP.

Goal: A folder of 15-40 images with matching .txt captions that all contain a rare trigger word, ready for any LoRA trainer.

- path: `prepare-lora-image-dataset/`
- keys: none
- tools: python3
- tested with: claude-opus-5-5
- checks: L1 executed · 2/2 via python-stdlib · reliability 2/2
<!-- lp:generated:end -->
