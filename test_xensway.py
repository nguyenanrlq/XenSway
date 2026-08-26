# test_xensway.py
"""
Tests for XenSway module.
"""

import unittest
from xensway import XenSway

class TestXenSway(unittest.TestCase):
    """Test cases for XenSway class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = XenSway()
        self.assertIsInstance(instance, XenSway)
        
    def test_run_method(self):
        """Test the run method."""
        instance = XenSway()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
