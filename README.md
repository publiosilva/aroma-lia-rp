# AromaLIA: A Language-Independent Approach to Detect Test Smells

## Abstract

Tests play a crucial role in ensuring the quality and reliability of software systems. However, test code is often susceptible to issues that can compromise its effectiveness and hinder long-term maintainability. Among these issues are *test smells*, which are poor design choices made by developers when writing test code. In recent years, this topic has gained significant attention, with numerous studies proposing techniques for detecting test smells across various programming languages. Although test smells are conceptually similar across languages, most existing detection approaches are language-specific, which limits their applicability and reusability. To address this limitation, we introduce *AromaLIA*, a language-independent approach for detecting test smells. Unlike existing solutions, AromaLIA employs a unified detection mechanism to detect test smells across multiple programming languages. To validate our approach, we developed a tool implementing AromaLIA for detecting ten types of test smells in five languages: C#, Java, Python, JavaScript, and TypeScript. We evaluated its effectiveness against three existing language-specific test smell detection tools using a pre-classified, manually validated dataset containing 830 instances of test smells. The AromaLIA-based tool achieved a precision of 0.97, a recall of 0.96, and an F1-score of 0.97, outperforming all three language-specific tools. AromaLIA paves the way for more reusable and broadly applicable test smell detection solutions, reducing the effort required to support new programming languages and advancing the state of cross-language software quality analysis.

## Repository Structure

```
├── analysis/                          # Analysis scripts and results
│   ├── scripts/                       # Python scripts for metric calculation and visualization
│   │   ├── calculate_aromalia_metrics.py
│   │   ├── calculate_pytest_smell_metrics.py
│   │   ├── calculate_tsdetect_metrics.py
│   │   ├── calculate_xnose_metrics.py
│   │   ├── generate_rq1_charts.py     # RQ1: Tool comparison charts
│   │   ├── generate_rq2_charts.py     # RQ2: Per-language performance charts
│   │   └── generate_rq3_charts.py     # RQ3: Per-smell analysis charts
│   └── results/                       # Generated metrics and figures
│       ├── aromalia-global-overall-metrics.csv
│       ├── aromalia-overall-per-language-metrics.csv
│       ├── aromalia-per-smell-per-language-metrics.csv
│       ├── fig-rq1-tools-comparison-bar.pdf
│       ├── fig-rq1-tools-precision-recall-scatter.pdf
│       ├── fig-rq2-f1-per-language-bar.pdf
│       ├── fig-rq3-difficulty-by-category-bar.pdf
│       ├── fig-rq3-f1-heatmap.pdf
│       └── fig-rq3-f1-per-smell-bar.pdf
│
├── dataset-files/                     # Test smell instances (830 total)
│   ├── CSharp/                        # 166 C# test files
│   ├── java/                          # 166 Java test files
│   ├── javascript/                    # 166 JavaScript test files
│   ├── python/                        # 166 Python test files
│   └── typescript/                    # 166 TypeScript test files
│
├── dataset-sheets/                    # Ground truth and metadata
│   ├── ground-truth/                  # Manually validated classifications
│   │   ├── csharp.csv
│   │   ├── java.csv
│   │   ├── javascript.csv
│   │   ├── python.csv
│   │   └── typescript.csv
│   └── original-uris/                 # Source repository information
│       ├── java-uris.csv
│       └── python-uris.csv
│
└── tool-execution/                    # Tool outputs and summaries
    ├── aromalia/                      # AromaLIA tool results
    │   ├── raw/                       # Raw JSON reports
    │   └── summary/                   # CSV summaries per language
    ├── pytest-smell/                  # pytest-smell tool results (Python)
    │   ├── raw/
    │   └── summary/
    ├── tsdetect/                      # TSDetect tool results (Java)
    │   ├── input/
    │   ├── raw/
    │   └── summary/
    └── xnose/                         # xNose tool results (C#)
        ├── raw/
        └── summary/
```

## Dataset

The dataset contains **830 manually validated test smell instances** across five programming languages:

- **C#**: 166 test files
- **Java**: 166 test files
- **Python**: 166 test files
- **JavaScript**: 166 test files
- **TypeScript**: 166 test files

Each instance represents one of **10 types of test smells** that are commonly found in test code. The ground truth classifications are available in the `dataset-sheets/ground-truth/` directory.

### Test Smells Covered

The dataset includes instances of various test smell types:
- Assertion Roulette
- Conditional Test Logic
- Duplicate Assert
- Empty Test
- Exception Handling
- Ignored Test
- Magic Number Test
- Redundant Print
- Sleepy Test
- Unknown Test

## Tools Evaluated

### AromaLIA (Our Approach)
A language-independent test smell detection tool that uses a unified detection mechanism across all five languages.

**Performance**:
- Precision: 0.97
- Recall: 0.96
- F1-Score: 0.97

### Baseline Tools

1. **pytest-smell**: Python-specific test smell detector
2. **TSDetect**: Java-specific test smell detector
3. **xNose**: C#-specific test smell detector

## Requirements

### Software Requirements
- Python 3.10 or higher
- pip package manager

### Python Dependencies

Install all required packages using:

```bash
pip install -r requirements.txt
```

Required packages:
- `pandas>=1.5.0` - Data manipulation and CSV processing
- `numpy>=1.21.0` - Numerical computations and bootstrap confidence intervals
- `matplotlib>=3.5.0` - Chart generation and visualization
- `seaborn>=0.11.0` - Statistical visualization styling
- `scikit-learn>=1.1.0` - Precision, recall, and F1-score metrics

## Setup

1. **Clone the repository**:
```bash
git clone <repository-url>
cd aroma-lia-saner-2026-rp
```

2. **Create a virtual environment** (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

## Reproducing the Results

### Step 1: Calculate Metrics

Run the metric calculation scripts for each tool:

```bash
# Calculate AromaLIA metrics
python analysis/scripts/calculate_aromalia_metrics.py

# Calculate baseline tool metrics
python analysis/scripts/calculate_pytest_smell_metrics.py
python analysis/scripts/calculate_tsdetect_metrics.py
python analysis/scripts/calculate_xnose_metrics.py
```

These scripts will generate CSV files in the `analysis/results/` directory containing precision, recall, and F1-scores for each tool.

### Step 2: Generate Visualizations

Generate charts for each research question:

```bash
# RQ1: How does AromaLIA compare to existing tools?
python analysis/scripts/generate_rq1_charts.py

# RQ2: How does AromaLIA perform across different languages?
python analysis/scripts/generate_rq2_charts.py

# RQ3: How does AromaLIA perform for different test smell types?
python analysis/scripts/generate_rq3_charts.py
```

The generated figures will be saved as PDF files in the `analysis/results/` directory.

## Research Questions

### RQ1: Tool Comparison
**How does AromaLIA compare to existing language-specific test smell detection tools?**

AromaLIA outperforms all three baseline tools in terms of precision, recall, and F1-score.

### RQ2: Cross-Language Performance
**How effective is AromaLIA across different programming languages?**

AromaLIA maintains high performance across all five languages, demonstrating true language independence.

### RQ3: Per-Smell Analysis
**How does AromaLIA perform for different types of test smells?**

AromaLIA shows consistent performance across different test smell categories, with varying levels of difficulty for different smell types.

## Results

All evaluation results are available in the `analysis/results/` directory:

- **Overall metrics**: Global performance across all languages and smells
- **Per-language metrics**: Performance breakdown by programming language
- **Per-smell metrics**: Performance breakdown by test smell type
- **Visualizations**: Bar charts, scatter plots, and heatmaps for comprehensive analysis

## Data Availability

- **Test Files**: Available in `dataset-files/` directory
- **Ground Truth**: Available in `dataset-sheets/ground-truth/` directory
- **Tool Outputs**: Available in `tool-execution/` directory
