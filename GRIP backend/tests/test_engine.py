"""
Unit tests for engine
"""
import sys
from pathlib import Path

# This line adds your project's root directory (the parent of 'tests' and 'src')
# to the list of places Python looks for code.
sys.path.append(str(Path(__file__).parent.parent))

# --- Your original imports will now work ---
import pytest
from src.core.engine import ResistanceScanner
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from src.core.engine import ResistanceScanner

def test_scanner_initialization():
    scanner = ResistanceScanner()
    assert scanner is not None
    assert len(scanner.genes) > 0

def test_scan():
    scanner = ResistanceScanner()
    # Add more tests here
    assert True