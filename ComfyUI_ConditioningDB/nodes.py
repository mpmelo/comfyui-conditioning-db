#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ComfyUI Conditioning Database - Custom Nodes
============================================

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
"""

import torch
import lmdb
import pickle
import os

class ConditioningDBLoader:
    """
    Loads pre-computed CLIP conditionings from an LMDB database.
    Replaces the standard CLIP Text Encode node.
    """

    def __init__(self):
        self.envs = {} # Cache LMDB environments

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "db_path": ("STRING", {"default": "path/to/conditioning_db.lmdb"}),
                "prompt_id": ("STRING", {"default": "0"}),
                "strength": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 10.0, "step": 0.1}),
            }
        }

    RETURN_TYPES = ("CONDITIONING", "STRING")
    RETURN_NAMES = ("conditioning", "original_text")
    FUNCTION = "load_conditioning"
    CATEGORY = "Conditioning/Database"

    def load_conditioning(self, db_path, prompt_id, strength):
        if not os.path.exists(db_path):
            raise FileNotFoundError(f"Database not found: {db_path}")

        # Open LMDB environment (read-only for safety)
        if db_path not in self.envs:
            self.envs[db_path] = lmdb.open(db_path, readonly=True, lock=False)

        env = self.envs[db_path]

        # Retrieve data
        with env.begin() as txn:
            # Keys are bytes in LMDB
            key_bytes = str(prompt_id).encode('utf-8')
            data_bytes = txn.get(key_bytes)

            if data_bytes is None:
                print(f"Warning: ID {prompt_id} not found in DB. Returning zero tensor.")
                # Return empty conditioning to avoid crash
                empty_tensor = torch.zeros((1, 77, 768)) 
                return ([[empty_tensor, {"pooled_output": torch.zeros((1, 768))}]], "ERROR: Not Found")

            # Deserialize
            data = pickle.loads(data_bytes)

            # Extract Tensors
            cond_tensor = data["cond"] # Expected shape [77, 768]
            pooled = data.get("pooled_output", None)
            text = data.get("text", "")

            # Apply Strength (simple linear scaling, optional)
            if strength != 1.0:
                cond_tensor = cond_tensor * strength

            # Ensure batch dimension [1, 77, 768]
            if len(cond_tensor.shape) == 2:
                cond_tensor = cond_tensor.unsqueeze(0)

            # ComfyUI Conditioning Format: [[tensor, dict]]
            output_dict = {"pooled_output": pooled} if pooled is not None else {}
            conditioning = [[cond_tensor, output_dict]]

            return (conditioning, text)

# Node Mapping
NODE_CLASS_MAPPINGS = {
    "ConditioningDBLoader": ConditioningDBLoader
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "ConditioningDBLoader": "Load Conditioning (LMDB)"
}
