# Contributing to ComfyUI Conditioning Database

Thank you for your interest in contributing! Here are some guidelines to help you get started.

## 🐛 Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When creating a bug report, include:

- A clear and descriptive title
- Steps to reproduce the issue
- Expected behavior
- Actual behavior
- Your environment (OS, Python version, PyTorch version)
- Any relevant logs or error messages

## 💡 Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- A clear and descriptive title
- A detailed description of the proposed functionality
- Any relevant examples or use cases
- Why this enhancement would be useful

## 🔧 Pull Requests

1. **Fork the repository** and create your branch from `main`
2. **Install development dependencies**:
   ```bash
   pip install -e ".[dev]"
   ```
3. **Make your changes**:
   - Follow the existing code style
   - Add docstrings to new functions/classes
   - Update documentation as needed
4. **Test your changes**:
   - Ensure existing functionality still works
   - Test with different CLIP models if applicable
5. **Commit your changes**:
   - Use clear and descriptive commit messages
   - Reference any related issues
6. **Push to your fork** and submit a pull request

## 📝 Code Style

- Follow PEP 8 guidelines
- Use type hints where appropriate
- Add docstrings for public functions and classes
- Keep functions focused and modular
- Use meaningful variable names

## 🧪 Testing

Before submitting a pull request:

1. Test the precompute script with different input formats
2. Test the ComfyUI node with generated databases
3. Verify that error handling works correctly
4. Test with different CLIP models if possible

## 📚 Documentation

- Update README.md if adding new features
- Add docstrings to new code
- Update CHANGELOG.md following Keep a Changelog format
- Include examples for new functionality

## 🤝 Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them get started
- Focus on constructive feedback
- Be patient with questions

## 📄 License

By contributing, you agree that your contributions will be licensed under the GPL-3.0-or-later license.

## 💬 Questions?

Feel free to open an issue with the "question" label if you need help or clarification.

Thank you for contributing! 🎉