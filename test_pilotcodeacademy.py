# test_pilotcodeacademy.py
"""
Tests for PilotCodeAcademy module.
"""

import unittest
from pilotcodeacademy import PilotCodeAcademy

class TestPilotCodeAcademy(unittest.TestCase):
    """Test cases for PilotCodeAcademy class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = PilotCodeAcademy()
        self.assertIsInstance(instance, PilotCodeAcademy)
        
    def test_run_method(self):
        """Test the run method."""
        instance = PilotCodeAcademy()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
