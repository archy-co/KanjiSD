#!/usr/bin/bash

# conda init bash
# source ~/.bashrc
# conda activate sd-lora

export MODEL_NAME="runwayml/stable-diffusion-v1-5"

export DATASET_DIR="./kanji_training_data_256_full_whiteBG"

# export OUTPUT_DIR="./256_full_whiteBG_lr1e-04_run0"
export OUTPUT_DIR="./256_full_whiteBG_lr1e-05_run0"
# export OUTPUT_DIR="./128_full_whiteBG_lr1e-05_run0"
# export OUTPUT_DIR="./256_full_whiteBG_lr1e-05_run1_enforced256"

accelerate launch --mixed_precision="no" train_text_to_image_lora.py \
  --dataloader_num_workers=16 \
  --caption_column="prompt" \
  --resume_from_checkpoint "latest" \
  --rank=8 \
  --pretrained_model_name_or_path=$MODEL_NAME \
  --train_data_dir=$DATASET_DIR \
  --resolution=256 --center_crop \
  --train_batch_size=2 \
  --gradient_accumulation_steps=2 \
  --max_train_steps=12000 \
  --learning_rate=1e-05 \
  --max_grad_norm=1 \
  --lr_scheduler="cosine" --lr_warmup_steps=0 \
  --output_dir=${OUTPUT_DIR} \
  --report_to=wandb \
  --checkpointing_steps=500 \
  --validation_epochs=100 \
  --validation_prompt="Kanji for mochi rice cake" \
  --seed=1488