# test_oracleanchor.py
"""
Tests for OracleAnchor module.
"""

import unittest
from oracleanchor import OracleAnchor

class TestOracleAnchor(unittest.TestCase):
    """Test cases for OracleAnchor class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = OracleAnchor()
        self.assertIsInstance(instance, OracleAnchor)
        
    def test_run_method(self):
        """Test the run method."""
        instance = OracleAnchor()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
