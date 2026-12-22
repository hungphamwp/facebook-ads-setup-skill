import sys
import tempfile
import unittest
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "scripts"))
import phan_tich_bao_cao as pt
import tinh_ngan_sach as ns


class KiemThu(unittest.TestCase):
    def test_ngan_sach(self):
        r = ns.tinh(600000, 20, 40, 9000000)
        self.assertAlmostEqual(r["gia_khach"], 48000)
        self.assertAlmostEqual(r["khach"], 187.5)
        self.assertEqual(r["du_nhom"], 0)
        with self.assertRaises(ValueError):
            ns.tinh(600000, 0, 40, 9000000)

    def test_doc_so(self):
        for vao, ra in [("1.234.567", 1234567), ("1,234.56", 1234.56), ("1.234,56", 1234.56),
                        ("250000", 250000), ("1.42", 1.42), ("1,42", 1.42), ("250.000", 250000),
                        ("0.125", 0.125), ("", 0), ("-", 0)]:
            self.assertAlmostEqual(pt.so(vao), ra, msg=vao)

    def test_danh_gia(self):
        self.assertEqual(pt.danh_gia(300, 0, 100), "NÊN TẮT")
        self.assertEqual(pt.danh_gia(200, 0, 100), "CHỜ THÊM")
        self.assertEqual(pt.danh_gia(1000, 20, 100), "CÓ THỂ TĂNG")
        self.assertEqual(pt.danh_gia(1000, 10, 100), "CHỜ THÊM")
        self.assertEqual(pt.danh_gia(0, 0, 100), "CHƯA CHẠY")

    def test_bao_cao_mau(self):
        ds = list(pt.doc(GOC / "examples/bao-cao-mau.csv"))
        self.assertEqual([pt.danh_gia(d["chi"], d["ket_qua"], 48000) for d in ds],
                         ["CÓ THỂ TĂNG", "CHỜ THÊM", "NÊN TẮT", "CHỜ THÊM"])

    def test_tieng_anh_cham_phay_va_dong_tong(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "a.csv"
            f.write_text("Ad name;Amount spent (USD);Results\nA;10,50;3\n;10,50;3\n", encoding="utf-8-sig")
            ds = list(pt.doc(f))
        self.assertEqual(len(ds), 1)
        self.assertAlmostEqual(ds[0]["chi"], 10.5)

    def test_tan_suat_3_so_le(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "a.csv"
            f.write_text("Ad name,Amount spent,Results,Frequency\nA,1000,3,1.234\n", encoding="utf-8")
            self.assertAlmostEqual(next(pt.doc(f))["tan_suat"], 1.234)

    def test_thieu_cot(self):
        with self.assertRaises(ValueError):
            pt.tim_cot(["Ad name", "Reach"])


if __name__ == "__main__":
    unittest.main()
