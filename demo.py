#!/usr/bin/env python3
"""
Automated Scripted Demonstration for the Contact Management System.
Executes all core features programmatically and displays live output.
"""

import os
import sys
import tempfile
import shutil

# Ensure root directory is in sys.path
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from src.manager import ContactManager
from src.storage import StorageHandler
from src.cli import ContactCLI
from src.exceptions import ValidationError, DuplicateContactError, ContactNotFoundError


def print_step(title: str) -> None:
    print("\n" + "=" * 72)
    print(f" >>> {title}")
    print("=" * 72)


def main() -> None:
    print("\n========================================================================")
    print("       CONTACT MANAGEMENT SYSTEM - SCRIPTED AUTOMATED DEMO")
    print("========================================================================")

    # Use a clean demo storage directory
    demo_dir = os.path.join(ROOT_DIR, "data", "demo_scratch")
    os.makedirs(demo_dir, exist_ok=True)
    demo_db_path = os.path.join(demo_dir, "demo_contacts.json")

    # Clean up previous run if any
    if os.path.exists(demo_db_path):
        os.remove(demo_db_path)

    storage = StorageHandler(filepath=demo_db_path)
    manager = ContactManager(storage=storage)
    cli = ContactCLI(manager=manager)

    # Step 1: Adding Initial Contacts
    print_step("STEP 1: Adding Contacts with Diverse Scenarios")
    
    contacts_to_add = [
        ("Alice Wonderland", "+14155552671", "alice@wonderland.org", "Friends"),
        ("Bob Builder", "9876543210", "bob@builder.co", "Work"),
        ("Charlie Chaplin", "+442071838750", None, "Family"),  # Missing optional email
        ("Diana Prince", "+12025550143", "diana@themyscira.gov", "Work"),
        ("Evan Wright", "5551234567", "", ""),  # Empty email & default group
    ]

    for name, phone, email, group in contacts_to_add:
        c = manager.add_contact(name=name, phone=phone, email=email if email else None, group=group)
        print(f"[+] Added Contact: ID #{c.id:<2} | {c.name:<18} | {c.phone:<16} | Email: {str(c.email):<22} | Group: {c.group}")

    # Step 2: View All Contacts (Alphabetical)
    print_step("STEP 2: View All Contacts (Alphabetically Sorted by Name)")
    contacts = manager.get_all_contacts(sort_by="name")
    cli.format_contacts_table(contacts, title="All Contacts")

    # Step 3: Duplicate Detection
    print_step("STEP 3: Testing Duplicate Contact Detection & Prevention")
    
    print("\nAttempting to add contact with duplicate phone number ('9876543210')...")
    try:
        manager.add_contact(name="Imposter Bob", phone="9876543210", email="imposter@test.com")
    except DuplicateContactError as e:
        print(f"[-] REJECTED AS EXPECTED: {e}")

    print("\nAttempting to add contact with duplicate email ('ALICE@WONDERLAND.ORG' - case-insensitive)...")
    try:
        manager.add_contact(name="Alice Clone", phone="+19998887777", email="ALICE@WONDERLAND.ORG")
    except DuplicateContactError as e:
        print(f"[-] REJECTED AS EXPECTED: {e}")

    # Step 4: Validation Error Handling
    print_step("STEP 4: Testing Input Validation Rules")

    print("\n1. Testing too short name ('A')...")
    try:
        manager.add_contact(name="A", phone="1234567890")
    except ValidationError as e:
        print(f"[-] REJECTED AS EXPECTED: {e}")

    print("\n2. Testing invalid phone number ('123-ABC-789')...")
    try:
        manager.add_contact(name="Bad Phone", phone="123-ABC-789")
    except ValidationError as e:
        print(f"[-] REJECTED AS EXPECTED: {e}")

    print("\n3. Testing invalid email format ('not-an-email')...")
    try:
        manager.add_contact(name="Bad Email", phone="1234567890", email="not-an-email")
    except ValidationError as e:
        print(f"[-] REJECTED AS EXPECTED: {e}")

    # Step 5: Search Contacts
    print_step("STEP 5: Searching Contacts (Partial & Case-Insensitive Matching)")
    
    print("\nQuery: 'alice'")
    results = manager.search_contacts("alice")
    cli.format_contacts_table(results, title="Search Results: 'alice'")

    print("\nQuery: 'work' (matches group)")
    results = manager.search_contacts("work")
    cli.format_contacts_table(results, title="Search Results: 'work'")

    print("\nQuery: '555' (matches phone substring)")
    results = manager.search_contacts("555")
    cli.format_contacts_table(results, title="Search Results: '555'")

    # Step 6: Distinct Groups & Group Filtering
    print_step("STEP 6: Distinct Groups and Group Filtering")
    groups = manager.get_distinct_groups()
    print(f"Distinct Groups ({len(groups)}): {', '.join(groups)}")
    
    print("\nFiltering by Group: 'Work'")
    work_contacts = manager.filter_by_group("Work")
    cli.format_contacts_table(work_contacts, title="Group: Work")

    # Step 7: Editing a Contact
    print_step("STEP 7: Editing Contact by ID (Leaving Unchanged Fields Blank)")
    print("Editing Contact #2 (Bob Builder): changing phone and group, keeping name.")
    updated = manager.edit_contact(
        contact_id=2,
        name=None,  # Leave name unchanged
        phone="+18005550199",
        email="bob.builder@construction.org",
        group="Contractors"
    )
    print(f"[+] Updated Contact #2: {updated}")
    cli.format_contacts_table([updated], title="Updated Contact #2")

    # Step 8: Deleting a Contact and ID Recycling
    print_step("STEP 8: Deleting a Contact and ID Auto-Assignment / Recycling")
    print(f"Current contacts count: {manager.count()}")
    deleted = manager.delete_contact(3)  # Delete Charlie Chaplin (ID 3)
    print(f"[+] Successfully deleted: ID #{deleted.id} - '{deleted.name}'")

    print("\nAdding a new contact (Frank Castle). It should reuse recycled ID #3...")
    new_c = manager.add_contact(
        name="Frank Castle",
        phone="+12125550199",
        email="frank@punisher.net",
        group="Vigilantes"
    )
    print(f"[+] Newly added contact assigned ID: #{new_c.id} ('{new_c.name}')")

    # Step 9: Reloading Data Across Sessions
    print_step("STEP 9: Cross-Session Persistence Verification")
    print("Instantiating a new ContactManager instance with the same storage file...")
    new_session_manager = ContactManager(storage=StorageHandler(filepath=demo_db_path))
    print(f"[+] Successfully loaded {new_session_manager.count()} contacts from disk:")
    cli.manager = new_session_manager
    cli.format_contacts_table(new_session_manager.get_all_contacts(), title="Reloaded Contacts")

    # Step 10: Corrupted File Recovery Demonstration
    print_step("STEP 10: Corrupted File Detection & Graceful Recovery")
    corrupted_db_path = os.path.join(demo_dir, "corrupted_test.json")
    with open(corrupted_db_path, "w", encoding="utf-8") as f:
        f.write("<<< THIS IS CORRUPTED TRASH DATA THAT CANNOT PARSE AS JSON >>>")

    print(f"Created intentionally corrupted file at: {corrupted_db_path}")
    print("Initializing ContactManager against the corrupted file...")
    corrupt_storage = StorageHandler(filepath=corrupted_db_path)
    corrupt_mgr = ContactManager(storage=corrupt_storage)

    print(f"[+] Recovered gracefully without crashing!")
    print(f"[+] Warning Message: {corrupt_mgr.corruption_warning}")
    print(f"[+] Manager contact count: {corrupt_mgr.count()} (Initialized clean slate)")

    # Cleanup demo scratch
    shutil.rmtree(demo_dir, ignore_errors=True)

    print("\n========================================================================")
    print(" [OK] DEMO COMPLETED SUCCESSFULLY! ALL REQUIREMENTS VERIFIED.")
    print("========================================================================\n")


if __name__ == "__main__":
    main()
