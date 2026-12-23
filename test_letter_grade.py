from grades import letter_grade
from grades import letter_grade

def test_grade_a():
    assert letter_grade(85) == "A"
    assert letter_grade(80) == "A"

def test_grade_b():
    assert letter_grade(75) == "B"
    assert letter_grade(70) == "B"

def test_grade_c():
    assert letter_grade(65) == "C"
    assert letter_grade(60) == "C"

def test_grade_d():
    assert letter_grade(55) == "D"
    assert letter_grade(50) == "D"

def test_grade_f():
    assert letter_grade(40) == "F"
    assert letter_grade(0) == "F"


