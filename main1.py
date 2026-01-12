import csv
import re
import os
from datetime import date, datetime
from typing import Dict, List, Tuple, ClassVar
from collections import Counter
from pydantic import BaseModel, EmailStr, ValidationError, field_validator

# Pydantic Model

class UserRecord(BaseModel):
    email: EmailStr
    name: str
    age: int
    phone: str
    registration_date: date 
    
    EMAIL_REGEX: ClassVar = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")

    @field_validator("email")
    def validate_email(cls, value: str) -> str:
        if not cls.EMAIL_REGEX.match(value):
            raise ValueError("invalid email")
        return value

    
    @field_validator("name")
    def validate_name(cls, value: str) -> str:
        if not value or not re.match(r"^[A-Za-z\s\-]+$", value):
            raise ValueError("invalid name")
        return value.title()

   
    @field_validator("age")
    def validate_age(cls, value: int) -> int:
        if not 18 <= value <= 100:
            raise ValueError("invalid age")
        return value


    @field_validator("phone", mode="before")
    def normalize_phone(cls, value: str) -> str:
        digits = re.sub(r"\D", "", value or "")
        if len(digits) > 10:
            digits = digits[-10:]
        if len(digits) != 10:
            raise ValueError("invalid phone")
        return digits

    
    @field_validator("registration_date", mode="before")
    def normalize_date(cls, value: str) -> date:
        for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y"):
            try:
                return datetime.strptime(value, fmt).date()
            except ValueError:
                continue
        raise ValueError("invalid date")


# CSV Processing
    

def process_csv(input_file: str) -> Tuple[List[Dict], List[Dict]]:
    valid_records = []
    invalid_records = []
    seen_emails = set()

    with open(input_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            errors = []

            try:
                user = UserRecord(**row)

                if user.email in seen_emails:
                    errors.append("duplicate email")
                else:
                    seen_emails.add(user.email)
                    valid_records.append({
                        "email": user.email,
                        "name": user.name,
                        "age": user.age,
                        "phone": user.phone,
                        "registration_date": user.registration_date.isoformat()
                    })

            except ValidationError as e:
                for err in e.errors():
                    errors.append(err["msg"])

            if errors:
                invalid_records.append({
                    "email": row.get("email", ""),
                    "name": row.get("name", ""),
                    "age": row.get("age", ""),
                    "phone": row.get("phone", ""),
                    "registration_date": row.get("registration_date", ""),
                    "error": "; ".join(sorted(set(errors)))
                })

    return valid_records, invalid_records

# Output Writers

def write_output_files(valid_records: List[Dict], invalid_records: List[Dict]):
    if valid_records:
        with open("valid_users.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(
                f,
                fieldnames=["email", "name", "age", "phone", "registration_date"]
            )
            writer.writeheader()
            writer.writerows(valid_records)

    if invalid_records:
        with open("invalid_users.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(
                f,
                fieldnames=["email", "name", "age", "phone", "registration_date", "error"]
            )
            writer.writeheader()
            writer.writerows(invalid_records)

# Summary Reporter

def print_summary(valid_records: List[Dict], invalid_records: List[Dict]):
    total = len(valid_records) + len(invalid_records)

    print("Summary Report")
    print(f"Total records processed: {total}")
    print(f"Valid records: {len(valid_records)}")
    print(f"Invalid records: {len(invalid_records)}")

    counter = Counter()
    for record in invalid_records:
        for err in record["error"].split("; "):
            counter[err] += 1

    if counter:
        print("\nMost common errors:")
        for err, count in counter.most_common():
            print(f"- {err}: {count}")


def main():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(BASE_DIR, "input_users.csv")


    print("Starting data validation pipeline...")
    print(f"Processing file: {input_file}\n")

    valid_records, invalid_records = process_csv(input_file)
    write_output_files(valid_records, invalid_records)
    print_summary(valid_records, invalid_records)

    print("\nPipeline completed!")
    print("Output files: valid_users.csv, invalid_users.csv")


if __name__ == "__main__":
    main()
