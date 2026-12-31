This is a small Python command-line tool for collecting personal information and displaying basic operating-system details.

## Usage

Run interactively:

```bash
python3 personal_info.py
```

Provide values directly:

```bash
python3 personal_info.py --name "Rafe" --age 20 --address "Dhaka"
```

Output as JSON:

```bash
python3 personal_info.py --name "Rafe" --age 20 --address "Dhaka" --json
```

To exclude OS details from JSON output:

```bash
python3 personal_info.py --name "Rafe" --age 20 --address "Dhaka" --json --no-os
```
