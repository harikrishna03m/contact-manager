# Python Console Contact Management System

A robust, enterprise-grade, console-based Contact Management System implemented purely using the **Python Standard Library**. This project follows modular software engineering principles with strict layer separation between presentation, business logic, data modeling, validation, and storage persistence.

---

## 📌 Problem Statement

Managing personal and professional contacts efficiently in lightweight terminal environments often suffers from issues like data loss, invalid input formats (e.g. malformed emails or phone numbers), duplicate records causing confusion, unhandled file corruption, and poor separation of concerns. A reliable contact management solution must ensure strict data integrity, intuitive CLI interactions, resilient persistence with automatic recovery mechanisms, and comprehensive testability without relying on heavy third-party dependencies.

---

## 🎯 Objectives

- Provide a seamless, menu-driven command-line interface for managing contacts.
- Implement strict field validation (names, international phone numbers, RFC-compliant emails, and groups).
- Prevent duplicate entries (enforcing unique phone numbers and unique case-insensitive emails).
- Guarantee zero data loss through atomic JSON storage operations and automatic corruption recovery.
- Maintain consistent contact ID auto-assignment and recycling across sessions.
- Deliver a clean modular codebase adhering to SOLID design principles with zero external dependencies.

---

## ✨ Key Features

| Feature | Description |
| :--- | :--- |
| **➕ Add Contact** | Add contacts with full name, phone number, optional email, and custom group/category. |
| **📋 View All Contacts** | Neatly formatted ASCII tabular view sorted alphabetically by name. |
| **🔍 Search Contacts** | Fast, partial, case-insensitive search across name, phone, email, and group. |
| **🏷️ Filter by Group** | Filter contacts by designated group (e.g., Family, Friends, Work, General). |
| **📁 Distinct Groups** | View all unique groups currently present with contact counts. |
| **✏️ Edit Contact** | Edit contact by ID with in-place defaults; pressing `Enter` keeps the current value. |
| **🗑️ Delete Contact** | Safely delete contacts with confirmation prompts. |
| **🔄 ID Recycling** | Automatically assigns the smallest unused positive integer ID, recycling deleted IDs. |
| **🛡️ Duplicate Detection** | Rejects duplicate phone numbers and duplicate email addresses on add and edit. |
| **💾 Resilient Persistence** | Atomic JSON file writing and graceful corruption detection with automatic `.bak` backups. |

---

## 🛠️ Technologies Used

- **Language**: Python 3.8+ (Compatible with Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13+)
- **Standard Library Modules**:
  - `re`: Regular expressions for pattern validation (email and phone formats).
  - `json`: Data serialization and deserialization.
  - `os` & `shutil`: File operations, atomic replace, directory management, and backups.
  - `tempfile`: Atomic temporary write handling.
  - `datetime`: Timestamping record creations, edits, and backup archives.
  - `unittest`: Comprehensive automated test suite.
  - `typing`: Type hinting across models, managers, and storage handlers.

---

## 📂 Project Structure

```
contact manager/
│
├── data/
│   └── contacts.json            # Persistent JSON database (auto-initialized)
│
├── src/
│   ├── __init__.py              # Package initializer
│   ├── exceptions.py            # Custom exceptions (ValidationError, DuplicateContactError, etc.)
│   ├── models.py                # Contact data model & serialization logic
│   ├── validators.py            # Input validation rules (name, phone, email, group)
│   ├── storage.py               # Atomic persistence & corruption recovery layer
│   ├── manager.py               # ContactManager business logic layer (CRUD, search, filter)
│   └── cli.py                   # Menu-driven CLI presentation layer & table formatter
│
├── tests/
│   ├── __init__.py              # Tests package initializer
│   ├── test_validators.py       # Unit tests for validation logic & boundaries
│   ├── test_models.py           # Unit tests for Contact model serialization & search
│   ├── test_manager.py          # Unit tests for ContactManager CRUD, duplicates, & IDs
│   └── test_storage.py          # Unit tests for storage, persistence & corruption recovery
│
├── demo.py                      # Automated end-to-end scripted demo showcasing all features
├── main.py                      # Application entry point
├── README.md                    # Project documentation
└── PROJECT_REPORT.md            # In-depth architectural & technical report
```

---

## 🚀 Setup & Run Instructions

### Prerequisites
- Python 3.8 or higher installed on your machine.
- No external packages or `pip install` commands are required.

### 1. Running the Interactive CLI
To launch the Contact Management System interactive console:
```bash
python main.py
```

### 2. Running the Automated Scripted Demo
To execute an end-to-end scripted demonstration that exercises every feature and displays real output:
```bash
python demo.py
```

### 3. Running the Automated Unit Test Suite
To run all test cases with verbose output:
```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

---

## 🧪 Testing Details

The test suite is built using Python's built-in `unittest` framework and covers:

1. **Normal Input**:
   - Creating, reading, updating, and deleting contacts with standard names, international phones, emails, and groups.
2. **Invalid Input**:
   - Empty/whitespace names, names shorter than 2 characters, non-alphanumeric names.
   - Malformed phone numbers with letters, invalid separators, or invalid lengths.
   - Malformed emails missing domain, user, or `@` symbols.
3. **Boundary Cases**:
   - Minimum name length (2 characters).
   - Minimum phone digits (7 digits).
   - Maximum phone digits (15 digits).
   - Underflow (6 digits) and overflow (16 digits) rejections.
4. **Duplicate Rejection**:
   - Duplicate phone rejection on addition.
   - Duplicate email rejection (case-insensitive) on addition.
   - Duplicate collision rejection when editing a contact to match another contact.
   - Verification that self-update does not trigger a duplicate error.
   - Allowing multiple contacts without emails (`None`).
5. **Missing Optional Data**:
   - Contacts created without email or with blank email strings.
   - Contacts created without group (defaulting automatically to `General`).
6. **Storage & Persistence**:
   - Graceful handling when data file is initially missing.
   - Atomic saving and reload across manager instances.
   - Graceful detection of corrupted JSON, archiving damaged files to timestamped `.bak` files, and reinitializing a clean database without crashing.
7. **ID Recycling**:
   - Reusing recycled lower IDs when earlier contacts are deleted.

---

## ⚠️ Limitations

- **Single-User Console Model**: Designed as a single-user local application without concurrent network multi-user locking.
- **Console Width**: Best viewed in terminals with at least 80 columns of width for table alignment.
- **In-Memory Cache**: All active contacts are loaded in-memory; optimized for up to tens of thousands of contacts (sufficient for personal/SMB contact books).

---

## 🔮 Future Improvements

1. **vCard (.vcf) and CSV Import/Export**: Support exporting contacts to standard vCard format for syncing with Google Contacts, iOS, or Outlook.
2. **Tagging & Multi-Group Association**: Allow assigning multiple tags/categories per contact (e.g. `["Colleague", "VIP"]`).
3. **Fuzzy Search**: Implement Levenshtein distance or soundex matching for typo-tolerant searches.
4. **Encrypted Storage**: Optional AES-256 encryption for contact data at rest using standard library cryptography or password protection.
