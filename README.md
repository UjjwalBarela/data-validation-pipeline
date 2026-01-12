# Data Validation and Transformation Pipeline - Assignment

## Overview
Build a Python script that validates and transforms user registration data from CSV files.

## Requirements

### Validation Rules
1. **Email**: Valid format, no duplicates (keep first occurrence)
2. **Name**: Non-empty, no special characters except spaces/hyphens, properly capitalized
3. **Age**: Integer between 18-100
4. **Phone**: 10 digits (normalize various formats to: 1234567890)
5. **Registration Date**: Valid date format (normalize to YYYY-MM-DD)

### Transformations
- Normalize phone: `123-456-7890` → `1234567890`
- Normalize date: `DD/MM/YYYY` or `YYYY-MM-DD` → `YYYY-MM-DD`
- Capitalize name: `john doe` → `John Doe`
- Remove duplicate emails (keep first occurrence)

### Output
- `valid_users.csv`: All valid records
- `invalid_users.csv`: Invalid records with error reason
- Console summary: Total processed, valid/invalid counts, most common errors

## Files Provided
- `main.py`: Skeleton code with function stubs
- `input_users.csv`: Sample input file with various edge cases

## Your Task
1. Implement all the TODO functions in `main.py`
2. Handle edge cases gracefully (missing values, invalid formats, etc.)
3. Test with the provided input file
4. Ensure output matches expected format

## Evaluation Criteria
- Code quality: Clean, readable, well-organized
- Error handling: Graceful handling of edge cases
- Problem-solving: Logical approach, not just copy-paste
- Understanding: Can explain code and decisions

## How to Run
```bash
python main.py
```

## Expected Output Files
After running, you should generate:
- `valid_users.csv`
- `invalid_users.csv`

Compare your output with the expected results to verify correctness.

