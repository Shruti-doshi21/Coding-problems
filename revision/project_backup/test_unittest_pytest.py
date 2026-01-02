# #problem 1:check func add usinf unitest
# import unittest
# def add(a, b):
#     return a + b 

# class TestAdd(unittest.TestCase):
#     def test_add_positive(self):
#         self.assertEqual(add(2,3), 5)

#     def test_add_negative(self):
#         self.assertEqual(add(-1,1), 0)

# if __name__ == "__main__":
#     unittest.main()

# #problem 2: using unitest check string reverse function
# import unittest

# def reverse_string(s):
#    return s[::-1]

# class TestReverse(unittest.TestCase):
#     def test_reverse_string(self):
#         self.assertEqual(reverse_string("hello"), "olleh")

# if __name__ == "__main__":
#     unittest.main()

# #problem 3: test even number using unittest
# import unittest

# def is_even(n):
#     return n % 2 == 0

# class TestIsEven(unittest.TestCase):
#     def test_is_even(self):
#         self.assertTrue(is_even(2))

#     def test_is_odd(self):
#         self.assertFalse(is_even(5))

# if __name__ == "__main__":
#     unittest.main()

# #problem 4: write a function that divides two num
# # import unittest

# # def divide(a,b):
# #     return a / b

# # class TestDivide(unittest.TestCase):
# #     def test_divide(self):
# #         self.assertEqual(divide(6,2), 3)

# #     def test_divide_zero(self):
# #         with
# # self.assertRaises( ZeroDivisionError): divide(3, 0)

# # if __name__ == "__main__":
# #     unittest.main()

# #problem 5: check list len
# import unittest

# def list_length(lst):
#     return len(lst)

# class TestLength(unittest.TestCase):
#     def test_list_length(self):
#         self.assertEqual(list_length([1, 2, 3]), 3)

#     def test_empty_list(self):
#         self.assertEqual(list_length([ ]), 0)

# if __name__ == "__main__":
#     unittest.main()

#problem 6: test uppercase using pytest
def to_upper(s):
    return s.upper()

def test_to_upper():
    assert to_upper("hello") == "HELLO"
    assert to_upper("python") == "PYTHON"

#problem 7: find max num from list
def max_num(lst):
    return max(lst)

def test_max_num():
    assert max_num([1, 2, 3]) == 3
    assert max_num([1,7, 8]) == 8

#problem 8: test palindrome
# def is_palindrome(word):
#     return word[::-1]

# def test_is_palindrome():
#     assert is_palindrome("madam") is True
#     assert is_palindrome("not") is False

#problem 9: parameterised test
# def multiply(a, b):
#     return a*b

# @pytest.mark.parametrize(
#     "a,b,expected",
#     [
#         (2,3,6),
#         (0,5,0),
#         (-1,2,-2)
#     ]
# )

# def test_multiply(a,b,expected):
#     assert multiply(a,b) == expected