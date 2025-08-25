# pip install pytest
# pip install pytest-cov
# pytest tests/
# python3 -m pytest --cov --cov-report=html

import pytest

from main import summarize
from phonebook import PhoneBook


def test_summarize_1():
    assert summarize(5, 7) == 12

@pytest.mark.xfail
def test_summarize_2():
    assert summarize(0, 7) == 7

@pytest.mark.skipif(True, reason='Боевой сервер')
def test_summarize_3():
    assert summarize(1, 7) == 8

@pytest.mark.parametrize(
    'a,b,expected',
    (
            (5, 7, 12),
            (-5, 7, 2),
            (5, -7, -2),
    )
)
def test_summarize_with_params(a, b, expected):
    assert summarize(a, b) == expected


@pytest.fixture
def create_phonebook():
    phonebook = PhoneBook()
    phonebook.add_contact('Мама', 124124124)
    phonebook.add_contact('папа', 999999999)
    phonebook.add_contact('братан', 345345623)
    phonebook.add_contact('Васек', 457373434)
    phonebook.add_contact('ПАПА', 888888888)
    yield phonebook
    del phonebook

def test_create_empty_phonebook():
    phonebook = PhoneBook()
    assert len(phonebook.get_all_contacts()) == 0

def test_add_contact(create_phonebook):
    phonebook = create_phonebook
    assert len(phonebook.get_all_contacts()) == 4

def test_find_exist_contact(create_phonebook):
    phonebook = create_phonebook
    assert phonebook.find_contact('МАМА') == 124124124

def test_find_non_exist_contact(create_phonebook):
    phonebook = create_phonebook
    assert phonebook.find_contact('Жора') is None