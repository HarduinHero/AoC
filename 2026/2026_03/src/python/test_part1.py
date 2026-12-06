import unittest
from main_part1 import main_p1

class TestExamplesPart1(unittest.TestCase) :
    def test_ex_1_1(self) :
        self.assertEqual(main_p1("src/examples/input_ex_1_1.txt"), 1)

    def test_ex_1_2(self) :
        self.assertEqual(main_p1("src/examples/input_ex_1_2.txt"), 1)

    def test_ex_1_3(self) :
        self.assertEqual(main_p1("src/examples/input_ex_1_3.txt"), 1)

    def test_ex_1_4(self) :
        self.assertEqual(main_p1("src/examples/input_ex_1_4.txt"), 1)

    def test_ex_2_1(self) :
        self.assertEqual(main_p1("src/examples/input_ex_2_1.txt"), 2)

    def test_ex_2_2(self) :
        self.assertEqual(main_p1("src/examples/input_ex_2_2.txt"), 2)

    def test_ex_2_3(self) :
        self.assertEqual(main_p1("src/examples/input_ex_2_3.txt"), 2)

    def test_ex_2_4(self) :
        self.assertEqual(main_p1("src/examples/input_ex_2_4.txt"), 2)

    def test_ex_5_1(self) :
        self.assertEqual(main_p1("src/examples/input_ex_5_1.txt"), 5)

    def test_ex_30_1(self) :
        self.assertEqual(main_p1("src/examples/input_ex_30_1.txt"), 30)

if __name__ == '__main__':
    unittest.main(verbosity=2)