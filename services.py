"""Business rules for VolunteerHub: validation and security helpers."""

import hashlib
import secrets

from database import get_setting, set_setting

PIN_SALT_KEY = "organizer_pin_salt"
PIN_HASH_KEY = "organizer_pin_hash"
PIN_MIN_LENGTH = 4
PIN_MAX_LENGTH = 8


def _hash_pin(pin: str, salt: str) -> str:
    """Salted SHA-256 digest of a PIN, as a hex string."""
    return hashlib.sha256((salt + pin).encode("utf-8")).hexdigest()


def is_valid_pin_format(pin: str) -> bool:
    """True if the PIN is all digits and within the allowed length."""
    return pin.isdigit() and PIN_MIN_LENGTH <= len(pin) <= PIN_MAX_LENGTH


def organizer_pin_is_set() -> bool:
    return get_setting(PIN_HASH_KEY) is not None


def set_organizer_pin(pin: str) -> None:
    """Store a new salt and salted hash; the PIN itself is never saved."""
    salt = secrets.token_hex(16)
    set_setting(PIN_SALT_KEY, salt)
    set_setting(PIN_HASH_KEY, _hash_pin(pin, salt))


def verify_organizer_pin(pin: str) -> bool:
    """True if the typed PIN matches the stored hash."""
    salt = get_setting(PIN_SALT_KEY)
    stored_hash = get_setting(PIN_HASH_KEY)
    if salt is None or stored_hash is None:
        return False
    typed_hash = _hash_pin(pin, salt)
    return secrets.compare_digest(typed_hash, stored_hash)  # constant-time compare
