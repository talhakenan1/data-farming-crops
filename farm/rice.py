"""
Module: rice
Defines the Rice crop class.
"""

class Rice():
    
    def __init__(self):
        """Initializes a Rice crop with 0 grains."""
        self.grains = 0
    
    
    def water(self):
        """Waters the rice crop, adding 5 grains."""
        self.grains += 5
    
    
    def transplant(self):
        """Transplants the rice crop, adding 10 grains."""
        self.grains += 10
    
    
    def ripe(self):
        """Returns True if the rice crop has at least 15 grains."""
        return self.grains >= 15


