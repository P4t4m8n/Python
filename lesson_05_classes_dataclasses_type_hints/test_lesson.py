"""Tests for lesson 5. From this folder, run `python -m unittest -f`."""

import copy
import dataclasses
import typing
import unittest

import exercises as ex
import questions as q

__unittest = True


class Test1Questions(unittest.TestCase):
    def check(self, name, expected, hint):
        answer = getattr(q, name)
        if answer is ...:
            self.fail(f"{name} is not answered yet (it is still ...)")
        if type(answer) is not type(expected) or answer != expected:
            self.fail(f"{name}: {answer!r} is not correct. {hint}")

    def test_q01(self):
        self.check("q1", 5, "Section 2: add changes a's value.")

    def test_q02(self):
        self.check("q2", 0, "Section 1: each instance has its own value.")

    def test_q03(self):
        self.check("q3", 5, "Section 2: add returns the updated value.")

    def test_q04(self):
        self.check("q4", False, "Section 1: each constructor call creates an instance.")

    def test_q05(self):
        self.check("q5", 2, "Section 4: fields are supplied in their declared order.")

    def test_q06(self):
        self.check("q6", 0, "Section 4: stock has a default.")

    def test_q07(self):
        self.check("q7", True, "Section 4: compare the field values.")

    def test_q08(self):
        self.check("q8", False, "Section 4: compare the field values.")

    def test_q09(self):
        self.check("q9", ["pen"], "Section 5: append changes first's list.")

    def test_q10(self):
        self.check("q10", [], "Section 5: the default factory makes separate lists.")

    def test_q11(self):
        self.check("q11", "Hi Ada", "Section 6: hints do not change the function body.")

    def test_q12(self):
        self.check("q12", False, "Section 6: hints are not enforced automatically.")


class Test2Exercises(unittest.TestCase):
    def test_01_greeter(self):
        ada = ex.Greeter("Ada")
        alan = ex.Greeter("Alan")
        self.assertEqual(ada.name, "Ada")
        self.assertEqual(ada.greet(), "Hello, Ada!")
        self.assertEqual(alan.greet(), "Hello, Alan!")

    def test_02_counter(self):
        first = ex.Counter(3)
        second = ex.Counter()
        self.assertEqual(first.add(2), 5)
        self.assertEqual(first.value, 5)
        self.assertEqual(second.value, 0)
        self.assertEqual(first.add(-3), 2)
        self.assertIsNone(first.reset())
        self.assertEqual(first.value, 0)

    def test_03_bank_account(self):
        account = ex.BankAccount(20)
        self.assertEqual(account.withdraw(5), 15)
        for invalid in (-1, 16):
            with self.subTest(amount=invalid):
                with self.assertRaises(ValueError):
                    account.withdraw(invalid)
                self.assertEqual(account.balance, 15)
        self.assertEqual(account.withdraw(15), 0)

    def test_04_product(self):
        self.assertTrue(dataclasses.is_dataclass(ex.Product), "Make Product a dataclass.")
        product = ex.Product("pen", 2, 5)
        self.assertEqual((product.name, product.price, product.stock), ("pen", 2, 5))
        self.assertEqual(ex.Product("book", 12).stock, 0)
        self.assertEqual(ex.Product("book", 12), ex.Product("book", 12, 0))
        self.assertEqual(
            typing.get_type_hints(ex.Product), {"name": str, "price": int, "stock": int}
        )

    def test_05_shopping_list(self):
        self.assertTrue(
            dataclasses.is_dataclass(ex.ShoppingList), "Make ShoppingList a dataclass."
        )
        first = ex.ShoppingList("first")
        second = ex.ShoppingList("second")
        self.assertIsNone(first.add("pen"))
        self.assertEqual(first.items, ["pen"])
        self.assertEqual(second.items, [])
        self.assertIsNot(first.items, second.items)
        self.assertEqual(ex.ShoppingList("third", ["book"]).items, ["book"])
        self.assertEqual(
            typing.get_type_hints(ex.ShoppingList), {"name": str, "items": list[str]}
        )

    def test_06_subtotal(self):
        self.assertEqual(ex.OrderLine("pen", 2, 3).subtotal(), 6)
        self.assertEqual(ex.OrderLine("book", 12, 0).subtotal(), 0)

    def test_07_order_total(self):
        lines = [ex.OrderLine("pen", 2, 3), ex.OrderLine("book", 12, 1)]
        original = copy.deepcopy(lines)
        self.assertEqual(ex.order_total(lines), 18)
        self.assertEqual(lines, original, "Do not change the supplied list or its items.")
        self.assertEqual(ex.order_total([]), 0)

    def test_08_double_all(self):
        self.assertEqual(
            typing.get_type_hints(ex.double_all),
            {"numbers": list[int], "return": list[int]},
            "Add the requested parameter and return type hints.",
        )
        numbers = [1, -2, 3]
        self.assertEqual(ex.double_all(numbers), [2, -4, 6])
        self.assertEqual(numbers, [1, -2, 3], "Do not change the supplied list.")
        self.assertEqual(ex.double_all([]), [])


if __name__ == "__main__":
    unittest.main()
