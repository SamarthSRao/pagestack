PageStack
===

Create an EPUB from a list of URLs so you can read web content offline on your favorite e-reader. I built it to bundle my favorite engineering blogs into books I can load on my Kindle.

## Setup

### Install as a package

```bash
pip install pagestack
```

### Run from source

1. Clone the repository and navigate into it.
2. Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Create a text file, for example `urls.txt`, and add one URL per line.
2. Run the script (if installed):

```bash
pagestack examples/urls.txt uber-schemaless.epub \
    --title "Uber Schemaless - Blogs" \
    --author "Uber Engineering"
```

If you do not pass any parameter and just run by passing `urls.txt`, the
script assumes sane defaults and generates an epub file.

3. If you have installed it from source, then you can run the following

```bash
python src/pagestack/main.py examples/urls.txt uber-schemaless.epub \
    --title "Uber Schemaless - Blogs" \
    --author "Uber Engineering"
```

## MOBI Support

PageStack now supports MOBI files in two ways:

### 1. Direct Downloads
If a URL in your `urls.txt` ends with `.mobi`, PageStack will download it directly as a standalone file instead of trying to process it as a webpage.

### 2. Output Conversion
You can export your article stack as a MOBI file by using the `--mobi` flag or by specifying an output filename ending in `.mobi`:

```bash
pagestack urls.txt --mobi
# OR
pagestack urls.txt my_book.mobi
```

**Note:** Converting to MOBI requires either [Calibre](https://calibre-ebook.com/) (`ebook-convert`) or [KindleGen](https://www.amazon.com/gp/feature.html?ie=UTF8&docId=1000765211) to be installed and available in your system's PATH.

## Publishing on PyPi

```bash
pip install twine
twine upload dist/*
```

## License

MIT
