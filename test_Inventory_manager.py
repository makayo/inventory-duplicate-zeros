import unittest
# Import the function from your logic file
from inventory_manager import duplicate_zeros

class TestInventoryManager(unittest.TestCase):
    
    def test_standard_case(self):
        inv = [4, 0, 1, 3, 0, 2, 5, 0]
        duplicate_zeros(inv)
        self.assertEqual(inv, [4, 0, 0, 1, 3, 0, 0, 2])

    def test_no_zeros(self):
        inv = [3, 2, 1]
        duplicate_zeros(inv)
        self.assertEqual(inv, [3, 2, 1])

    def test_all_zeros(self):
        inv = [0, 0, 0]
        duplicate_zeros(inv)
        self.assertEqual(inv, [0, 0, 0])

    def test_trailing_zero_at_edge(self):
        # A zero at the very end shouldn't change anything
        inv = [1, 2, 0]
        duplicate_zeros(inv)
        self.assertEqual(inv, [1, 2, 0])

    def test_zero_near_edge(self):
        # Zero at second-to-last spot; only one 0 should remain at the end
        inv = [1, 0, 2]
        duplicate_zeros(inv)
        self.assertEqual(inv, [1, 0, 0])
    
    
if __name__ == "__main__":
    # We run the tests and store the result
    suite = unittest.TestLoader().loadTestsFromTestCase(TestInventoryManager)
    runner = unittest.TextTestRunner(verbosity=1)
    result = runner.run(suite)

    # Custom celebratory message
    if result.wasSuccessful():
        print("\n" + "="*30)
        print("✨ ALL TESTS PASSED! ✨")
        print("="*30)    