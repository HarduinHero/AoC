import unittest
from main_part2 import main_p2

class TestExamplesPart1(unittest.TestCase) :
    def test_ex_1_1(self) :
        self.assertEqual(main_p2("src/examples/input_ex_1_1.txt"), 1)

    def test_ex_1_2(self) :
        self.assertEqual(main_p2("src/examples/input_ex_1_2.txt"), 1)

    def test_ex_1_3(self) :
        self.assertEqual(main_p2("src/examples/input_ex_1_3.txt"), 1)

    def test_ex_1_4(self) :
        self.assertEqual(main_p2("src/examples/input_ex_1_4.txt"), 5)

    def test_ex_1_5(self) :
        self.assertEqual(main_p2("src/examples/input_ex_1_5.txt"), 1)

    def test_ex_1_6(self) :
        self.assertEqual(main_p2("src/examples/input_ex_1_6.txt"), 1)

    def test_ex_1_7(self) :
        self.assertEqual(main_p2("src/examples/input_ex_1_7.txt"), 1)



    def test_ex_2_1(self) :
        self.assertEqual(main_p2("src/examples/input_ex_2_1.txt"), 2)

    def test_ex_2_2(self) :
        self.assertEqual(main_p2("src/examples/input_ex_2_2.txt"), 2)

    def test_ex_2_3(self) :
        self.assertEqual(main_p2("src/examples/input_ex_2_3.txt"), 4)

    def test_ex_2_4(self) :
        self.assertEqual(main_p2("src/examples/input_ex_2_4.txt"), 3)

    

    def test_ex_5_1(self) :
        self.assertEqual(main_p2("src/examples/input_ex_5_1.txt"), 6)

    def test_ex_5_2(self) :
            self.assertEqual(main_p2("src/examples/input_ex_5_2.txt"), 5)



    def test_ex_6_1(self) :
        self.assertEqual(main_p2("src/examples/input_ex_6_1.txt"), 6)

    def test_ex_6_2(self) :
            self.assertEqual(main_p2("src/examples/input_ex_6_2.txt"), 6)



    def test_ex_30_1(self) :
        self.assertEqual(main_p2("src/examples/input_ex_30_1.txt"), 50)



    def test_ex_196_1(self) :
            self.assertEqual(main_p2("src/examples/input_ex_196_1.txt"), 196)

if __name__ == '__main__':
    unittest.main(verbosity=2)