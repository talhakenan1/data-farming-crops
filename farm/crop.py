# pylint: disable=too-few-public-methods
"""
Module: crop
Defines the base Crop parent class.
"""

class Crop:
    """Base class representing a generic crop."""

    def __init__(self):
        """Initializes a crop with zero grains."""
        self.grains = 0
    
    def ripe(self):
        """Returns True if the crop has at least 15 grains, otherwise False."""
        return self.grains >= 15