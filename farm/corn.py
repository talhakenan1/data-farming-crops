"""
Module: corn
Defines the Corn crop class.
"""

class Corn:

    def __init__(self):
        """Initializes a Corn crop with 0 grains."""
        self.grains = 0

    
    def water(self):
        """Waters the corn crop, adding 10 grains."""
        self.grains += 10

    
    def ripe(self):
        """Returns True if the corn crop has at least 15 grains."""
        return self.grains >= 15


