import unittest
from my_func.math import sum

class TestMySum(unittest.TestCase):

    def test_my_sum_list(self):
        test_params = [
            [4, 1, 3, 2],
            [-4, 3, -3, 14],
            [10., 0],
        ]
        for i, test_param in enumerate(test_params):
            with self.subTest(f"subtest #{i}"):
                self.assertEqual(10, sum(test_param), "Sum of list must be 10")

    def test_my_sum_bool_value_exception(self):
        test_param = [4, True, 3, False, 2]
        self.assertRaises(ValueError, sum, test_param)

    def test_my_sum_list_fail(self):
        test_param = [5, 4, 1, 3, 2]
        self.assertNotEqual(10, sum(test_param), "Sum of list not be 10")

    def test_my_sum_tuple(self):
        test_param = (4, 1, 3, 2)
        self.assertEqual(10, sum(test_param), "Sum of tuple must be 10")

    def test_my_sum_dict(self):
        test_param = {4, 1, 3, 2}
        self.assertEqual(10, sum(test_param), "Sum of dict must be 10")

if __name__ == '__main__':
    unittest.main()