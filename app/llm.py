from transformers import (
    AutoProcessor,
    AutoModelForCausalLM,
    AutoConfig,
)
from huggingface_hub import snapshot_download
import torch
import os
from accelerate import init_empty_weights, load_checkpoint_and_dispatch


def load_gemma_model(
    model_id="google/gemma-3n-e4b-it", offload_dir="./offload", cache_dir="./hf_cache"
):
    os.makedirs(offload_dir, exist_ok=True)
    local_model_path = snapshot_download(model_id, cache_dir=cache_dir)
    config = AutoConfig.from_pretrained(model_id)
    with init_empty_weights():
        model = AutoModelForCausalLM.from_config(config)
    model = load_checkpoint_and_dispatch(
        model,
        local_model_path,
        device_map={"": "cpu"},
        offload_folder=offload_dir,
    )
    processor = AutoProcessor.from_pretrained(model_id)
    if hasattr(model, "tie_weights"):
        model.tie_weights()
    return model, processor
