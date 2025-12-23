# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2025-12-23

### Added
- Initial release of ComfyUI Conditioning Database
- ConditioningDBLoader custom node for ComfyUI
- Pre-compute script for generating LMDB databases from prompts
- Support for CSV and text file input formats
- Batch processing for efficient embedding generation
- Support for CLIP models from HuggingFace
- SD1.5 and SDXL compatible embedding storage
- GPL-3.0-or-later license
- Comprehensive documentation and examples

### Features
- Fast LMDB-based storage for instant conditioning loading
- Reduced GPU memory usage by avoiding real-time CLIP encoding
- Configurable conditioning strength parameter
- Support for custom CLIP models via HuggingFace
- Automatic handling of missing prompts with graceful fallback

[0.1.0]: https://github.com/mpmelo/comfyui-conditioning-db/releases/tag/v0.1.0