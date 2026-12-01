import unittest
from production.policy import Context, authorize
class PolicyTests(unittest.TestCase):
    def test_cross_tenant(self):
        self.assertEqual(authorize(Context("a","u","admin"),"b","read_crm"),"deny")
    def test_read(self):
        self.assertEqual(authorize(Context("a","u","viewer"),"a","read_crm"),"allow_read")
    def test_write(self):
        self.assertEqual(authorize(Context("a","u","operator"),"a","send_message"),"require_approval")
    def test_viewer(self):
        self.assertEqual(authorize(Context("a","u","viewer"),"a","quote"),"deny")
    def test_unknown(self):
        self.assertEqual(authorize(Context("a","u","admin"),"a","delete_all"),"deny")
    def test_missing_identity(self):
        self.assertEqual(authorize(Context("a","","admin"),"a","read_crm"),"deny")
