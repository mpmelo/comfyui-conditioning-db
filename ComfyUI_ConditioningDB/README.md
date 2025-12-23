# ComfyUI Conditioning Database

A custom node project to pre-compute CLIP text embeddings and load them instantly in ComfyUI.

## Components

1. **ConditioningDBLoader Node**: A ComfyUI custom node that replaces "CLIP Text Encode". It reads from a high-performance LMDB database.
2. **Pre-compute Script**: A standalone Python script to generate the database from a list of prompts.

## Installation

1. Copy the `ComfyUI_ConditioningDB` folder into your `ComfyUI/custom_nodes/` directory.
2. Install requirements for the generator script:
   ```bash
   pip install lmdb transformers torch
   ```

## Usage

### Step 1: Generate the Database
Run the pre-compute script on your CSV or Text file of prompts.

```bash
python precompute_clips.py --input my_prompts.csv --output my_db.lmdb
```

### Step 2: Use in ComfyUI
1. Add the node: `Conditioning > Database > Load Conditioning (LMDB)`.
2. Point `db_path` to your generated `.lmdb` folder (e.g., `C:/Projects/my_db.lmdb`).
3. Set `prompt_id` to the ID/Row number from your input file (e.g., "0", "1", "5").
4. Connect the `conditioning` output directly to your **KSampler** (Positive or Negative slot).

## Data Structure
The database stores pickled dictionaries:
```python
{
    "cond": Tensor([77, 768]),
    "pooled_output": Tensor([768]),
    "text": "The original prompt text"
}
```
