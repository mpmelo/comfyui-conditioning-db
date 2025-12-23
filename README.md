# ComfyUI Conditioning Database

A high-performance solution for pre-computing and loading CLIP text embeddings in ComfyUI using LMDB database storage.

## 🚀 Features

- **Fast Loading**: Pre-computed embeddings stored in LMDB for instant access
- **ComfyUI Integration**: Custom nodes that seamlessly replace standard CLIP Text Encode
- **Memory Efficient**: Reduces GPU memory usage by avoiding real-time CLIP encoding
- **Batch Processing**: Efficient batch generation of embeddings from CSV/text files
- **Compatible**: Works with standard Stable Diffusion CLIP models

## 📦 Installation

### Option 1: Install as Package

```bash
git clone https://github.com/mpmelo/comfyui-conditioning-db.git
cd comfyui-conditioning-db
pip install -e .
```

### Option 2: ComfyUI Custom Node

1. Navigate to your ComfyUI custom nodes directory:
   ```bash
   cd ComfyUI/custom_nodes/
   ```

2. Clone the repository:
   ```bash
   git clone https://github.com/mpmelo/comfyui-conditioning-db.git
   ```

3. Install dependencies:
   ```bash
   cd comfyui-conditioning-db
   pip install -r requirements.txt
   ```

## 🎯 Usage

### Step 1: Generate Conditioning Database

Create a CSV file with prompts or use a text file with one prompt per line:

```csv
prompt
"a beautiful landscape with mountains"
"portrait of a cat wearing a hat"
"futuristic city at sunset"
```

Generate the LMDB database:

```bash
precompute-clips --input prompts.csv --output_db conditioning.lmdb
```

Or using the script directly:
```bash
python precompute_clips.py --input prompts.csv --output_db conditioning.lmdb --model "openai/clip-vit-large-patch14"
```

### Step 2: Use in ComfyUI

1. Start ComfyUI
2. Look for the **ConditioningDBLoader** node under `Conditioning/Database`
3. Set the database path and prompt ID
4. Connect to your model as you would with a regular CLIP Text Encode node

## 📁 Project Structure

```
comfyui-conditioning-db/
├── ComfyUI_ConditioningDB/     # ComfyUI custom node package
│   ├── __init__.py             # Node registration
│   ├── nodes.py                # ConditioningDBLoader node
│   └── README.md               # Installation guide
├── precompute_clips.py         # Database generation script
├── pyproject.toml              # Project configuration
├── README.md                   # This file
└── LICENSE                     # GPL-3.0 license
```

## ⚡ Performance Benefits

- **Instant Loading**: No CLIP model loading time in ComfyUI
- **Reduced VRAM**: CLIP model not loaded in GPU memory
- **Batch Efficiency**: Generate thousands of embeddings offline
- **Consistent Results**: Same prompt always produces identical embeddings

## 🔧 Configuration Options

### Database Generation

| Parameter | Description | Default |
|-----------|-------------|---------|
| `--input` | Input CSV/TXT file | Required |
| `--output_db` | Output LMDB path | `conditioning_db.lmdb` |
| `--model` | HuggingFace CLIP model | `openai/clip-vit-large-patch14` |
| `--batch_size` | Processing batch size | `1` |

### ComfyUI Node

| Parameter | Description | Default |
|-----------|-------------|---------|
| `db_path` | Path to LMDB database | Required |
| `prompt_id` | ID/index of prompt | `0` |
| `strength` | Conditioning strength | `1.0` |

## 🛠️ Requirements

- Python 3.8+
- PyTorch
- Transformers
- LMDB
- ComfyUI (for custom node usage)

## 📋 Supported Models

- OpenAI CLIP models (`openai/clip-vit-*`)
- Any HuggingFace CLIP-compatible text encoder
- SD1.5 and SDXL compatible embeddings

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the GNU General Public License v3.0 or later - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- HuggingFace Transformers team
- ComfyUI developers
- LMDB developers

## 📞 Support

- Create an issue on [GitHub](https://github.com/mpmelo/comfyui-conditioning-db/issues)
- Check the [ComfyUI documentation](https://github.com/comfyanonymous/ComfyUI)

---

Made with ❤️ by [mpmelo](https://github.com/mpmelo)