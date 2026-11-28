import auth
from pathlib import Path
import tempfile
import importlib
importlib.reload(auth)

test_file = "Data/users.txt"

def show_checks(checks):
    """Print PASS or FAIL for each (passed, description) pair."""
    for passed, description in checks:
        print("PASS" if passed else "FAIL", "-", description)
    print("\nAll checks passed." if all(p for p, _ in checks) else "\nFix the lines marked FAIL, save, and run again.")


show_checks([
    (auth.login_user_safe("nobody", "whatever1", test_file)[0] is False,       "login before any user exists does not crash"),
    (auth.register_user("anna", "short", test_file)[0] is False,          "a password under 8 characters is refused"),
    (auth.register_user("anna", "longenough1@", test_file)[0] is True,     "register works"),
    (auth.register_user("Anna", "longenough1@", test_file)[0] is False,    "a duplicate username is refused (even with a capital)"),
    (auth.login_user_safe("anna", "longenough1@", test_file)[0] is True,        "the right password is accepted"),
    (auth.login_user_safe("anna", "wrong-password", test_file)[0] is False,    "the wrong password is refused"),
    # ("longenough1" not in test_file.read_text(),                          "the plain password is not in the file"),
])