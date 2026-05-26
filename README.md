# Keyword Planner Tool

A comprehensive Python tool for generating, analyzing, and planning short-tail and long-tail keywords for SEO and content marketing.

## Features

- **Keyword Classification**: Automatically identifies short-tail (1-2 words) and long-tail (3+ words) keywords
- **Search Volume Estimation**: Provides estimated search volumes based on keyword type
- **Competition Analysis**: Assesses competition levels (Low, Medium, High)
- **Relevance Scoring**: Calculates relevance scores based on seed keywords
- **Keyword Generation**: Generates variations from seed keywords using:
  - Question-based patterns (what, how, why, when, where)
  - Intent modifiers (informational, commercial, transactional, navigational)
  - Long-tail patterns and templates
- **Expansion**: Expands short-tail keywords into long-tail variations
- **Filtering**: Filter by keyword type or competition level
- **Sorting**: Sort by search volume, relevance, or word count
- **Export**: Export results to JSON or CSV format

## Installation

No external dependencies required. Uses only Python standard library.

```bash
python keyword_planner.py --help
```

## Usage Examples

### Generate variations from a seed keyword
```bash
python keyword_planner.py -g "email marketing" -n 15
```

### Process multiple seed keywords with expansion
```bash
python keyword_planner.py -s "python programming" "web development" -e -n 20
```

### Filter by keyword type (long-tail only)
```bash
python keyword_planner.py -s "digital marketing" -t long-tail -n 15
```

### Filter by competition level
```bash
python keyword_planner.py -s "SEO tools" -c Low -n 10
```

### Sort by relevance score
```bash
python keyword_planner.py -s "content marketing" --sort relevance -n 10
```

### Export to JSON
```bash
python keyword_planner.py -s "keyword research" -o output.json
```

### Export to CSV
```bash
python keyword_planner.py -s "link building" -o output.csv
```

### Read keywords from input file
```bash
python keyword_planner.py -i keywords.txt -o results.json
```

### Combined example with all features
```bash
python keyword_planner.py -s "machine learning" "AI" -e -t long-tail -c Medium --sort relevance -n 25 -o ml_keywords.json
```

## Command-Line Options

| Option | Short | Description |
|--------|-------|-------------|
| `--input` | `-i` | Input file with keywords (one per line) |
| `--seed` | `-s` | Seed keywords for planning |
| `--generate` | `-g` | Generate variations from a seed keyword |
| `--expand` | `-e` | Expand short-tail to long-tail keywords |
| `--output` | `-o` | Output file (JSON or CSV) |
| `--filter-type` | `-t` | Filter by keyword type (short-tail/long-tail) |
| `--filter-competition` | `-c` | Filter by competition level (Low/Medium/High) |
| `--top` | `-n` | Show top N keywords (default: 10) |
| `--sort` | | Sort criteria (search_volume/relevance/word_count) |

## Output Format

### JSON Output
```json
[
  {
    "keyword": "best email marketing tools",
    "type": "long-tail",
    "word_count": 4,
    "search_volume_estimate": 3500,
    "competition_level": "Medium",
    "relevance_score": 0.85
  }
]
```

### CSV Output
```csv
Keyword,Type,Word Count,Search Volume,Competition,Relevance Score
best email marketing tools,long-tail,4,3500,Medium,0.85
```

## Keyword Classification

- **Short-tail**: 1-2 words (e.g., "SEO", "digital marketing")
  - Higher search volume
  - More competitive
  - Less specific intent

- **Long-tail**: 3+ words (e.g., "best SEO tools for small business")
  - Lower search volume
  - Less competitive
  - More specific intent
  - Higher conversion potential

## Programmatic Usage

```python
from keyword_planner import KeywordPlanner

# Initialize planner
planner = KeywordPlanner()

# Generate variations
variations = planner.generate_variations("content marketing", num_variations=20)

# Process keywords
results = planner.process_keywords(variations)

# Filter by type
long_tail = planner.filter_by_type("long-tail")

# Get top keywords
top_keywords = planner.get_top_keywords(n=10, sort_by="relevance")

# Display summary
planner.display_summary()

# Export results
planner.export_to_json("keywords.json")
planner.export_to_csv("keywords.csv")
```

## Algorithm Details

### Search Volume Estimation
- Short-tail: 5,000 - 100,000 (base range)
- Long-tail: 100 - 5,000 (base range)
- Adjusted downward for longer keywords (4+ words: -50%, 6+ words: -70%)

### Competition Assessment
- Short-tail: Weighted toward High/Medium
- Long-tail: Weighted toward Low/Medium

### Relevance Scoring
- Based on seed keyword matches
- Exact match bonus (+0.3)
- Partial match scoring (up to 0.7)
- Final score: 0.0 - 1.0

## License

MIT License - Free to use and modify.
