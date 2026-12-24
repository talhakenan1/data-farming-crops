"""
Module: rice
Defines the Rice crop class.
"""

from farm.crop import Crop

class Rice(Crop):
    """Represents a rice crop."""

    def water(self):
        """Waters the rice crop, adding 5 grains."""
        self.grains += 5

    def transplant(self):
        """Transplants the rice crop, adding 10 grains."""
        self.grains += 10





