#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pre-compute CLIP Conditionings to LMDB
======================================

Author: mpmelo <mpmelo@gmail.com>
Copyright (C) 2025 mpmelo

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.

This script reads prompts from a CSV/Text file, encodes them using 
HuggingFace Transformers (simulating Stable Diffusion's CLIP), 
and stores them in an LMDB database.

Requirements:
  pip install torch transformers lmdb safetensors

Usage:
  python precompute_clips.py --input prompts.csv --output my_db.lmdb --model "openai/clip-vit-large-patch14"
"""

import argparse
import lmdb
import torch
import csv
import pickle
import sys
from transformers import CLIPTextModel, CLIPTokenizer
from tqdm import tqdm

def get_clip_embeddings(tokenizer, text_encoder, prompts, device):
    """
    Generates embeddings compatible with SD1.5 format.
    Returns: (cond_tensor, pooled_output)
    """
    text_inputs = tokenizer(
        prompts,
        padding="max_length",
        max_length=tokenizer.model_max_length,
        truncation=True,
        return_tensors="pt"
    ).to(device)

    with torch.no_grad():
        text_embeddings = text_encoder(text_inputs.input_ids)[0]
        # In standard SD1.5, we often just need the last hidden state.
        # Some workflows need pooled output (SDXL). We save both.
        pooled_output = text_encoder(text_inputs.input_ids).pooler_output

    return text_embeddings, pooled_output

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=str, required=True, help="Input CSV file (column 'prompt') or TXT file")
    parser.add_argument("--output_db", type=str, default="conditioning_db.lmdb", help="Output LMDB directory path")
    parser.add_argument("--model", type=str, default="openai/clip-vit-large-patch14", help="HuggingFace model ID (e.g. openai/clip-vit-large-patch14 for SD1.5)")
    parser.add_argument("--batch_size", type=int, default=1)
    parser.add_argument("--device", type=str, default="cuda" if torch.cuda.is_available() else "cpu")
    args = parser.parse_args()

    # 1. Load Model
    print(f"Loading model: {args.model} on {args.device}...")
    try:
        tokenizer = CLIPTokenizer.from_pretrained(args.model)
        text_encoder = CLIPTextModel.from_pretrained(args.model).to(args.device)
    except Exception as e:
        print(f"Error loading model: {e}")
        sys.exit(1)

    # 2. Read Prompts
    prompts = []
    ids = []

    if args.input.endswith('.csv'):
        with open(args.input, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for i, row in enumerate(reader):
                p = row.get('generated_prompt') or row.get('prompt') # Support multiple column names
                if p:
                    prompts.append(p)
                    # Use row ID or index as key
                    ids.append(str(row.get('id', i)).encode('utf-8'))
    else:
        with open(args.input, 'r', encoding='utf-8') as f:
            for i, line in enumerate(f):
                if line.strip():
                    prompts.append(line.strip())
                    ids.append(str(i).encode('utf-8'))

    print(f"Found {len(prompts)} prompts. Starting encoding...")

    # 3. Initialize LMDB
    # map_size is max DB size in bytes. 10GB = 10 * 1024**3
    env = lmdb.open(args.output_db, map_size=10 * 1024**3)

    # 4. Process and Store
    with env.begin(write=True) as txn:
        for i in tqdm(range(0, len(prompts), args.batch_size)):
            batch_prompts = prompts[i:i + args.batch_size]
            batch_ids = ids[i:i + args.batch_size]

            # Generate Embeddings
            conds, pools = get_clip_embeddings(tokenizer, text_encoder, batch_prompts, args.device)

            for j, (cond, pool, key_id) in enumerate(zip(conds, pools, batch_ids)):
                # ComfyUI Conditioning Structure:
                # Internal structure usually [[tensor, {"pooled_output": pooled}]]
                # We store a dict to be flexible
                data_to_store = {
                    "cond": cond.cpu(), # Tensor [77, 768]
                    "pooled_output": pool.cpu(), # Tensor [768]
                    "text": batch_prompts[j] # Metadata
                }

                # Serialize using pickle (fastest for Python-to-Python)
                # For higher security across untrusted sources, safetensors bytes is better, 
                # but pickle is standard for local cache.
                txn.put(key_id, pickle.dumps(data_to_store))

    print(f"\nDone! Saved to {args.output_db}")
    print(f"Keys format: 0, 1, 2... (encoded as bytes)")

if __name__ == "__main__":
    main()
