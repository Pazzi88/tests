# python3 -m unittest

import unittest


from main import summarize
from phonebook import PhoneBook

server_prod = True


class TestMain(unittest.TestCase):
    def test_summarize_1(self):
        # AAA
        # Arrange
        x = 5
        y = 7
        expected = 12

        # Act
        result = summarize(x, y)

        # Assert
        self.assertEqual(expected, result)

    def test_summarize_2(self):
        x = -5
        y = 7
        expected = 2
        result = summarize(x, y)
        self.assertEqual(expected, result)

    @unittest.expectedFailure
    def test_summarize_3(self):
        x = 0
        y = 7
        expected = 7
        result = summarize(x, y)
        self.assertEqual(expected, result)

    @unittest.skipIf(server_prod, 'Боевой сервер')
    def test_summarize_4(self):
        x = 1
        y = 7
        expected = 8
        result = summarize(x, y)
        self.assertEqual(expected, result)

    def test_summarize_params(self):
        for i, (a, b, expected) in enumerate((
            (5, 7, 12),
            (-5, 7, 2),
            (5, -7, -2),
        )):
            with self.subTest(i):
                assert summarize(a, b) == expected


class TestPhoneBook(unittest.TestCase):
    def setUp(self):
        self.phonebook = PhoneBook()
        self.phonebook.add_contact('Мама', 124124124)
        self.phonebook.add_contact('папа', 999999999)
        self.phonebook.add_contact('братан', 345345623)
        self.phonebook.add_contact('Васек', 457373434)
        self.phonebook.add_contact('ПАПА', 888888888)

    def tearDown(self):
        del self.phonebook

    def test_create_empty_phonebook(self):
        phonebook = PhoneBook()
        self.assertEqual(len(phonebook.get_all_contacts()), 0)

    def test_add_contact(self):
        self.assertEqual(len(self.phonebook.get_all_contacts()), 4)

    def test_find_exist_contact(self):
        self.assertEqual(self.phonebook.find_contact('МАМА'), 124124124)

    def test_find_non_exist_contact(self):
        self.assertIsNone(self.phonebook.find_contact('Жора'))
