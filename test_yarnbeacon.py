# test_yarnbeacon.py
"""
Tests for YarnBeacon module.
"""

import unittest
from yarnbeacon import YarnBeacon

class TestYarnBeacon(unittest.TestCase):
    """Test cases for YarnBeacon class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = YarnBeacon()
        self.assertIsInstance(instance, YarnBeacon)
        
    def test_run_method(self):
        """Test the run method."""
        instance = YarnBeacon()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
