<!-- lp:generated:start -->
# Image & video LoRA training (public packs): pack index

Space `image-video-lora-public` · category ai-training · visibility public-approved · owner waleed

## ai-training

### prepare-lora-image-dataset 0.1.0

Get an image LoRA dataset ready before paying for GPU time: every image captioned with the trigger word, minimum size met, duplicates removed. Stdlib checker reads PNG, JPEG and WebP.

Goal: A folder of 15-40 images with matching .txt captions that all contain a rare trigger word, ready for any LoRA trainer.

- path: `prepare-lora-image-dataset/`
- keys: none
- tools: python3
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via python-stdlib · reliability 8/8
<!-- lp:generated:end -->
