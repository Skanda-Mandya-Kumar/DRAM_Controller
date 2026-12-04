import unittest
from model import *

class ModelTest(unittest.TestCase):
    def test_reference(self):
        b=Bank(); self.assertEqual(b.request(0,0),(28,False)); self.assertEqual(b.request(0,28),(42,True))

if __name__ == "__main__": unittest.main()
