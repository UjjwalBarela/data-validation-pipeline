"""
Data Validation and Transformation Pipeline

This module processes user registration data from CSV files,
validates it according to business rules, and outputs valid/invalid records.
"""

import csv
import re
from datetime import datetime
from typing import Dict, List, Tuple


def validate_email(email: str) -> Tuple[bool, str]:
    """
    Validate email format and check for duplicates.
    
    Args:
        email: Email string to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # TODO: Implement email validation
    # - Check email format (use regex)
    # - Return (True, "") if valid, (False, "error message") if invalid
    pass


def validate_name(name: str) -> Tuple[bool, str]:
    """
    Validate name: non-empty, no special characters except spaces/hyphens.
    
    Args:
        name: Name string to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # TODO: Implement name validation
    pass


def validate_age(age: str) -> Tuple[bool, str]:
    """
    Validate age: integer between 18-100.
    
    Args:
        age: Age string to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # TODO: Implement age validation
    pass


def normalize_phone(phone: str) -> str:
    """
    Normalize phone number to format: 1234567890 (10 digits, no formatting).
    
    Args:
        phone: Phone string in various formats
        
    Returns:
        Normalized phone number (10 digits) or empty string if invalid
    """
    # TODO: Implement phone normalization
    # Handle formats like: "123-456-7890", "(123) 456-7890", "123.456.7890", etc.
    pass


def validate_phone(phone: str) -> Tuple[bool, str]:
    """
    Validate phone number: must be 10 digits after normalization.
    
    Args:
        phone: Phone string to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # TODO: Implement phone validation
    pass


def normalize_date(date_str: str) -> str:
    """
    Normalize date to YYYY-MM-DD format.
    
    Handles formats like:
    - YYYY-MM-DD
    - DD/MM/YYYY
    - MM/DD/YYYY (if ambiguous, prefer DD/MM/YYYY)
    
    Args:
        date_str: Date string in various formats
        
    Returns:
        Normalized date in YYYY-MM-DD format or empty string if invalid
    """
    # TODO: Implement date normalization
    pass


def validate_date(date_str: str) -> Tuple[bool, str]:
    """
    Validate registration date format.
    
    Args:
        date_str: Date string to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # TODO: Implement date validation
    pass


def capitalize_name(name: str) -> str:
    """
    Capitalize name properly (first letter of each word).
    
    Example: "john doe" -> "John Doe", "MARY JANE" -> "Mary Jane"
    
    Args:
        name: Name string to capitalize
        
    Returns:
        Properly capitalized name
    """
    # TODO: Implement name capitalization
    pass


def process_csv(input_file: str) -> Tuple[List[Dict], List[Dict]]:
    """
    Process CSV file and return valid and invalid records.
    
    Args:
        input_file: Path to input CSV file
        
    Returns:
        Tuple of (valid_records, invalid_records)
        Each record is a dict with keys: email, name, age, phone, registration_date
    """
    valid_records = []
    invalid_records = []
    
    # TODO: Implement CSV processing
    # 1. Read CSV file
    # 2. For each row:
    #    - Validate all fields
    #    - Transform/normalize fields
    #    - Check for duplicate emails
    #    - Add to valid_records or invalid_records with error reason
    
    return valid_records, invalid_records


def write_output_files(valid_records: List[Dict], invalid_records: List[Dict]):
    """
    Write valid and invalid records to separate CSV files.
    
    Args:
        valid_records: List of valid record dicts
        invalid_records: List of invalid record dicts (should have 'error' key)
    """
    # TODO: Write valid_records to 'valid_users.csv'
    # TODO: Write invalid_records to 'invalid_users.csv' (include error column)
    pass


def print_summary(valid_records: List[Dict], invalid_records: List[Dict]):
    """
    Print summary report to console.
    
    Args:
        valid_records: List of valid record dicts
        invalid_records: List of invalid record dicts
    """
    # TODO: Print summary statistics
    # - Total records processed
    # - Valid vs invalid count
    # - Most common validation errors
    pass


def main():
    """Main function to run the pipeline."""
    input_file = "input_users.csv"
    
    print("Starting data validation pipeline...")
    print(f"Processing file: {input_file}\n")
    
    # Process CSV
    valid_records, invalid_records = process_csv(input_file)
    
    # Write output files
    write_output_files(valid_records, invalid_records)
    
    # Print summary
    print_summary(valid_records, invalid_records)
    
    print("\nPipeline completed!")
    print("Output files: valid_users.csv, invalid_users.csv")


if __name__ == "__main__":
    main()

