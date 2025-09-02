import unittest
from clean_code.dirty.naming.dta_rcrd_10 import DtaRcrd10


class TestDtaRcrd10(unittest.TestCase):
    def test_serverProt(self):
        data_record = DtaRcrd10()
        data_record.serverProt = "12345"
        self.assertEqual(data_record.serverProt, "12345")


if __name__ == "__main__":
    unittest.main()
