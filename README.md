# Image Enhancer

A beginner Python project that uses the Pillow library to experiment with image enhancement.

## Features

- Adjusts image color saturation using Pillow's `ImageEnhance`.
- Processes multiple images from an input folder.
- Saves enhanced images to a separate output folder.
- Preserves original filenames and file extensions.

## Requirements

- Python 3.14+
- Pillow

Install Pillow:

```bash
pip install Pillow
```

## Usage

1. Place your images inside the `images` folder.
2. Run `main.py`.
3. Find the enhanced images inside the `edited-images` folder.

## Example Results

The following examples demonstrate the original images alongside their enhanced versions.

| Original | Enhanced |
|---|---|
| ![Original Example 1](images/example-1.jpg) | ![Enhanced Example 1](edited-images/example-1_edited.jpg) |
| ![Original Example 2](images/example-2.jpg) | ![Enhanced Example 2](edited-images/example-2_edited.jpg) |
| ![Original Example 3](images/example-3.jpg) | ![Enhanced Example 3](edited-images/example-3_edited.jpg) |

## Technologies Used

- Python
- Pillow (PIL)

## What I Learned

- Working with images using Pillow.
- Using `ImageEnhance` to modify image properties.
- Working with file paths using `os.path`.
- Processing multiple files using loops.
- Separating filenames from file extensions using `os.path.splitext()`.
