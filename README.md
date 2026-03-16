# Lab Experiment CSV Generator

A simple and highly customizable tool for automatically generating laboratory experiment result forms as `.csv` files.

Originally designed for a specific experiment (which lacked scalability and had hard-coded replication parameters), this program has been rewritten to be a general-purpose, scalable utility. It now supports arbitrary experimental factors, configurable repetitions, dynamic measurement targets, and includes both an interactive Text User Interface (TUI) and a Command-Line Interface (CLI).

## Features

- **Dynamic Experimental Factors**: Add as many factors (e.g., Bacteria, Treatment, Concentration) and levels as needed.
- **Configurable Repetitions**: Set custom repetition layers (e.g., Biological replicates, Technical replicates, Timepoints) with exact counts.
- **Custom Measurement Targets**: Specify blank columns for exactly what you intend to measure (e.g., Zone of inhibition, OD600).
- **Interactive TUI Mode**: A straightforward, interactive, terminal-based user interface to easily configure and generate forms.
- **CLI Mode**: Full command-line support for easy integration into automation scripts.
- **UTF-8 Support**: Generates properly formatted CSV files compatible with Excel and other common spreadsheet applications across operating systems.

## Prerequisites

- Python 3.x

## Usage

### Interactive TUI Mode

By default, running the program without arguments will launch the interactive Text User Interface (TUI):

```bash
python main.py
```

The TUI provides a simple menu where you can visually add factors, repetitions, measurement targets, configure the output file, and generate your CSV.

### Command-Line Interface (CLI) Mode

You can also run the generator completely via the command-line by providing configuration flags. This is particularly useful for automated workflows.

```bash
python main.py -f "Factor Name" "Level 1" "Level 2" [...] \
               -r "Repetition Name" <count> \
               -t "Target 1" -t "Target 2" [...] \
               -o "output_filename.csv"
```

#### CLI Examples:

**Example 1: Generating a complex microbiological assay layout**

```bash
python main.py -f "Bacteria" "E.coli" "S.aureus" \
               -f "Drug" "Penicillin" "Amoxicillin" "Control" \
               -r "Bio rep" 3 \
               -r "Tech rep" 2 \
               -t "Zone of inhibition (mm)" \
               -t "Notes" \
               -o "micro_assay_results.csv"
```

**Example 2: A simpler experiment setup**

```bash
python main.py -f "Temperature" "20C" "25C" "30C" \
               -r "Replicate" 5 \
               -t "Growth Rate" \
               -o "temp_experiment.csv"
```

#### CLI Options:

- `-h`, `--help`: Show the help message and exit.
- `--tui`: Force launch the interactive TUI mode.
- `-f`, `--factor`: Define a factor and its levels. (Format: Name Level1 Level2...)
- `-r`, `--repetition`: Define a repetition and its count. (Format: Name Count)
- `-t`, `--target`: Define a measurement target (creates an empty column).
- `-o`, `--output`: Output CSV filename (defaults to `experiment_results.csv`).

## Further Development Ideas

- Graphical User Interface (GUI) implementation.
- Export options to other formats (e.g., Excel `.xlsx`).
- Save and load configuration templates.
