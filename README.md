# tovoice

A Python script that reads a CSV-formatted Anki deck and generates Korean text-to-speech audio files for each card using Microsoft's Edge TTS engine.

## Purpose

When studying Korean with Anki, adding audio pronunciation to flashcards can be annoying. tovoice automates this by batch-generating `.mp3` files from an Anki CSV export, saving each one as a named audio file ready to be imported back into your deck.

## Technologies Used

- **Python 3**
- [`edge-tts`](https://github.com/rany2/edge-tts) — Microsoft Edge TTS API wrapper for Python
- [`asyncio`](https://docs.python.org/3/library/asyncio.html) — Python standard library for async execution

## Setup & Installation

### Prerequisites

- Python 3.7+
- pip

### Install Dependencies

```bash
pip install edge-tts
```

### Prepare Your Anki CSV

Export your Anki deck as a `.csv` file. Each row should be formatted as:

```
word,translation
```

For example:

```
사과,apple
고양이,cat
물,water
```

The script uses the **first column** as the output filename and the **second column** as the text to synthesize.

## Usage

```bash
python main.py your_deck.csv
```

Generated `.mp3` files are saved to a `voices/` directory in the current folder:

```
voices/
├── 사과-voice.mp3
├── 고양이-voice.mp3
└── 물-voice.mp3
```

## Key Features

- Batch processes an entire Anki CSV deck in one command
- Uses the `ko-KR-SunHiNeural` voice — a natural-sounding Korean neural TTS voice
- Automatically creates the `voices/` output directory if it doesn't exist
- Simple two-column CSV format, compatible with standard Anki exports

## My Contribution

I designed and wrote the entire script including the CSV parsing logic, async TTS calls via `edge-tts`, and the file output structure.

## Reflection

The main challenge was working with `asyncio` to run async TTS calls synchronously inside a regular for loop. Using `asyncio.run()` per iteration works but is slightly inefficient. A future improvement would be to gather all coroutines and run them concurrently with `asyncio.gather()` for much faster batch processing on large decks.
