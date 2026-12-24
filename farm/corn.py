"""
Module: corn
Defines the Corn crop class.
"""

from farm.crop import Crop

class Corn(Crop):
    """Represents a corn crop."""

    def water(self):
        """Waters the corn crop, adding 10 grains."""
        self.grains += 10



