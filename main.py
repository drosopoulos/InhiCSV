import csv
import itertools
import os
import sys
import argparse

class SimpleTUI:
    def __init__(self):
        self.factors = []
        self.repetitions = []
        self.targets = []
        self.output_file = "experiment_results.csv"

    def clear(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_header(self):
        self.clear()
        print("="*60)
        print(" "*10 + "Lab Experiment CSV Generator (TUI)")
        print("="*60)
        print()

    def pause(self):
        input("\nPress Enter to continue...")

    def run(self):
        while True:
            self.print_header()
            print("Current Configuration:")
            print(f"  1. Factors: {len(self.factors)}")
            for f in self.factors:
                print(f"     - {f['name']} ({len(f['levels'])} levels: {', '.join(f['levels'])})")

            print(f"  2. Repetitions: {len(self.repetitions)}")
            for r in self.repetitions:
                print(f"     - {r['name']} ({r['count']} times)")

            print(f"  3. Measurement Targets: {len(self.targets)}")
            for t in self.targets:
                print(f"     - {t}")

            print(f"  4. Output File: {self.output_file}")
            print()
            print("Actions:")
            print("  [F] Add Factor (e.g., Bacteria, Treatment)")
            print("  [R] Add Repetition (e.g., Bio rep, Tech rep)")
            print("  [T] Add Measurement Target (e.g., Zone of inhibition)")
            print("  [O] Set Output File")
            print("  [C] Clear Configuration")
            print("  [G] Generate CSV")
            print("  [Q] Quit")
            print()
            choice = input("Select an action: ").strip().upper()

            if choice == 'F':
                self.add_factor()
            elif choice == 'R':
                self.add_repetition()
            elif choice == 'T':
                self.add_target()
            elif choice == 'O':
                self.set_output()
            elif choice == 'C':
                self.clear_config()
            elif choice == 'G':
                self.generate()
            elif choice == 'Q':
                break
            else:
                print("Invalid choice.")
                self.pause()

    def add_factor(self):
        self.print_header()
        print("--- Add New Factor ---")
        name = input("Enter factor name (e.g., Bacteria, Drug, Temperature) or leave empty to cancel: ").strip()
        if not name:
            return

        levels = []
        while True:
            level = input(f"Enter level for '{name}' (or leave empty to finish): ").strip()
            if not level:
                if not levels:
                    print("You must enter at least one level.")
                    continue
                break
            levels.append(level)

        self.factors.append({"name": name, "levels": levels})
        print(f"Factor '{name}' added successfully.")
        self.pause()

    def add_repetition(self):
        self.print_header()
        print("--- Add New Repetition ---")
        name = input("Enter repetition name (e.g., Bio rep, Tech rep, Timepoint) or leave empty to cancel: ").strip()
        if not name:
            return

        while True:
            count_str = input(f"Enter number of repetitions for '{name}': ").strip()
            if not count_str:
                return
            try:
                count = int(count_str)
                if count < 1:
                    print("Count must be >= 1.")
                    continue
                break
            except ValueError:
                print("Please enter a valid integer.")

        self.repetitions.append({"name": name, "count": count})
        print(f"Repetition '{name}' added successfully.")
        self.pause()

    def add_target(self):
        self.print_header()
        print("--- Add Measurement Target ---")
        name = input("Enter measurement target name (e.g., Zone of inhibition (mm), OD600) or empty to cancel: ").strip()
        if not name:
            return
        self.targets.append(name)
        print(f"Target '{name}' added successfully.")
        self.pause()

    def set_output(self):
        self.print_header()
        print("--- Set Output File ---")
        name = input(f"Enter output filename [current: {self.output_file}]: ").strip()
        if name:
            if not name.endswith('.csv'):
                name += '.csv'
            self.output_file = name
            print(f"Output file set to '{self.output_file}'.")
            self.pause()

    def clear_config(self):
        self.factors = []
        self.repetitions = []
        self.targets = []
        self.output_file = "experiment_results.csv"
        print("Configuration cleared.")
        self.pause()

    def generate(self):
        self.print_header()
        print("--- Generating CSV ---")
        if not self.factors:
            print("Error: You must define at least one factor.")
            self.pause()
            return

        headers = [f["name"] for f in self.factors] + [r["name"] for r in self.repetitions] + self.targets
        factor_levels = [f["levels"] for f in self.factors]
        rep_ranges = [range(1, r["count"] + 1) for r in self.repetitions]

        all_combinations = list(itertools.product(*(factor_levels + rep_ranges)))

        try:
            with open(self.output_file, mode='w', newline='', encoding='utf-8-sig') as file:
                writer = csv.writer(file)
                writer.writerow(headers)
                for combo in all_combinations:
                    row = list(combo) + [""] * len(self.targets)
                    writer.writerow(row)
            print(f"Successfully generated '{self.output_file}' with {len(all_combinations)} rows!")
        except Exception as e:
            print(f"Error writing to file: {e}")

        self.pause()

def main():
    parser = argparse.ArgumentParser(description="Lab Experiment CSV Generator")
    parser.add_argument('--tui', action='store_true', help="Launch interactive Text User Interface (default if no arguments are provided)")
    parser.add_argument('-f', '--factor', action='append', nargs='+', help="Define a factor and its levels. Format: Name Level1 Level2...")
    parser.add_argument('-r', '--repetition', action='append', nargs=2, help="Define a repetition and its count. Format: Name Count")
    parser.add_argument('-t', '--target', action='append', help="Define a measurement target.")
    parser.add_argument('-o', '--output', default="experiment_results.csv", help="Output CSV filename.")

    args = parser.parse_args()

    # Determine if we should run TUI
    # Run TUI if specifically requested, or if no CLI definition args were provided
    if args.tui or (not args.factor and not args.repetition and not args.target):
        try:
            tui = SimpleTUI()
            tui.run()
        except KeyboardInterrupt:
            print("\nExiting...")
            sys.exit(0)
    else:
        # Run CLI mode
        factors = []
        if args.factor:
            for f in args.factor:
                if len(f) < 2:
                    print(f"Error: Factor '{f[0]}' must have at least one level.")
                    sys.exit(1)
                factors.append({"name": f[0], "levels": f[1:]})
        else:
            print("Error: At least one factor must be defined.")
            sys.exit(1)

        repetitions = []
        if args.repetition:
            for r in args.repetition:
                try:
                    count = int(r[1])
                    if count < 1:
                        raise ValueError
                    repetitions.append({"name": r[0], "count": count})
                except ValueError:
                    print(f"Error: Repetition count for '{r[0]}' must be a positive integer.")
                    sys.exit(1)

        targets = args.target if args.target else []
        output_file = args.output if args.output.endswith('.csv') else args.output + '.csv'

        headers = [f["name"] for f in factors] + [r["name"] for r in repetitions] + targets
        factor_levels = [f["levels"] for f in factors]
        rep_ranges = [range(1, r["count"] + 1) for r in repetitions]

        all_combinations = list(itertools.product(*(factor_levels + rep_ranges)))

        try:
            with open(output_file, mode='w', newline='', encoding='utf-8-sig') as file:
                writer = csv.writer(file)
                writer.writerow(headers)
                for combo in all_combinations:
                    row = list(combo) + [""] * len(targets)
                    writer.writerow(row)
            print(f"Successfully generated '{output_file}' with {len(all_combinations)} rows.")
        except Exception as e:
            print(f"Error writing to file: {e}")
            sys.exit(1)

if __name__ == "__main__":
    main()
