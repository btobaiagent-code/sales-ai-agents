import unittest
from decimal import Decimal
from marketplace.engine import Agent, Opportunity, match, commission_preview
class Tests(unittest.TestCase):
    def test_matching(self):
        o=Opportunity("o","t","chemical","Gujarat")
        agents=[Agent("a","t",("chemical",),("Gujarat",),8,True),Agent("b","other",("chemical",),("Gujarat",),10,True),Agent("c","t",("chemical",),("Gujarat",),10)]
        self.assertEqual([x["agent_id"] for x in match("t",o,agents)],["a"])
    def test_tenant(self):
        with self.assertRaises(PermissionError): match("x",Opportunity("o","t","chemical","Gujarat"),[])
    def test_commission(self):
        self.assertEqual(commission_preview(Decimal("250000"),Decimal("2.5"))["amount"],"6250.00")
    def test_invalid(self):
        with self.assertRaises(ValueError): commission_preview(Decimal("-1"),Decimal("2"))
