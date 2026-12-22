#!/usr/bin/env python3
"""Đọc CSV từ Trình quản lý quảng cáo, gợi ý tắt / chờ / tăng cho từng quảng cáo.

So số kết quả thật với số kỳ vọng (tiền chi / giá mục tiêu) theo phân phối Poisson.
"""
import argparse
import csv
import math
import re
import sys

COT = {
    "ten": ["ad name", "tên quảng cáo", "ad set name", "tên nhóm quảng cáo", "campaign name", "tên chiến dịch"],
    "chi": ["amount spent", "số tiền đã chi tiêu", "chi tiêu"],
    "ket_qua": ["results", "kết quả"],
    "hien_thi": ["impressions", "lượt hiển thị"],
    "nhap": ["link clicks", "số lượt click vào liên kết", "lượt click vào liên kết", "số lần nhấp vào liên kết"],
    "tan_suat": ["frequency", "tần suất"],
}


def so(x):
    """Đọc số kiểu 1,234.56 / 1.234,56 / 1.234.567 / 250000."""
    x = re.sub(r"[^\d.,-]", "", x or "")
    if x in ("", "-"):
        return 0.0
    if "," in x and "." in x:
        thap_phan = max(x.rfind(","), x.rfind("."))
        nguyen = re.sub(r"[.,]", "", x[:thap_phan])
        return float(f"{nguyen}.{x[thap_phan + 1:]}")
    for d in ",.":
        if d in x:
            phan = x.split(d)
            la_nghin = all(len(i) == 3 for i in phan[1:]) and phan[0].lstrip("-") not in ("", "0")
            if len(phan) > 2 or la_nghin:
                return float("".join(phan))
            return float(".".join(phan))
    return float(x)


def tim_cot(dau, tu_chon=None):
    chuan = {re.sub(r"\s*\(.*?\)", "", h).strip().lower(): h for h in dau if h}
    ra = {}
    for khoa, ten in COT.items():
        if tu_chon and tu_chon.get(khoa):
            if tu_chon[khoa] not in dau:
                raise ValueError(f"Không có cột '{tu_chon[khoa]}'")
            ra[khoa] = tu_chon[khoa]
        else:
            ra[khoa] = next((chuan[t] for t in ten if t in chuan), None)
    thieu = [k for k in ("ten", "chi", "ket_qua") if not ra[k]]
    if thieu:
        raise ValueError(f"Thiếu cột {thieu}. Cột đang có: {dau}. Dùng --cot-ten, --cot-chi, --cot-ket-qua để chỉ định.")
    return ra


def poisson_duoi(k, ky_vong):
    """P(X <= k)."""
    if k < 0:
        return 0.0
    if ky_vong <= 0:
        return 1.0
    return min(1.0, sum(math.exp(-ky_vong + i * math.log(ky_vong) - math.lgamma(i + 1)) for i in range(int(k) + 1)))


def danh_gia(chi, ket_qua, gia_muc_tieu, nguong=0.05):
    ky_vong = chi / gia_muc_tieu
    if chi <= 0:
        return "CHƯA CHẠY"
    if poisson_duoi(ket_qua, ky_vong) <= nguong:
        return "NÊN TẮT"
    if ket_qua >= 5 and 1 - poisson_duoi(ket_qua - 1, ky_vong) <= nguong:
        return "CÓ THỂ TĂNG"
    return "CHỜ THÊM"


def doc(duong_dan, tu_chon=None):
    with open(duong_dan, encoding="utf-8-sig", newline="") as f:
        mau = f.read(4096)
        f.seek(0)
        dau_dong = mau.splitlines()[0] if mau else ""
        ngan = max(",;\t", key=dau_dong.count)
        r = csv.DictReader(f, delimiter=ngan)
        cot = tim_cot(r.fieldnames or [], tu_chon)
        for d in r:
            ten = (d.get(cot["ten"]) or "").strip()
            if not ten:  # dòng tổng của Ads Manager
                continue
            dong = {k: (ten if k == "ten" else so(d.get(c)) if c else None) for k, c in cot.items()}
            if cot["tan_suat"]:  # tần suất luôn nhỏ, dấu chấm hay phẩy đều là phần thập phân
                dong["tan_suat"] = float((d.get(cot["tan_suat"]) or "0").strip().replace(",", ".").replace("-", "") or 0)
            yield dong


def tien(x):
    return f"{x:,.0f}".replace(",", ".")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv")
    p.add_argument("--gia-muc-tieu", type=float, required=True, help="Giá tối đa mỗi kết quả, cùng đơn vị tiền với báo cáo")
    p.add_argument("--cot-ten")
    p.add_argument("--cot-chi")
    p.add_argument("--cot-ket-qua")
    a = p.parse_args()
    if a.gia_muc_tieu <= 0:
        p.error("--gia-muc-tieu phải lớn hơn 0")
    try:
        ds = list(doc(a.csv, {"ten": a.cot_ten, "chi": a.cot_chi, "ket_qua": a.cot_ket_qua}))
    except (ValueError, OSError) as e:
        sys.exit(f"Lỗi: {e}")
    if not ds:
        sys.exit("Lỗi: báo cáo không có dòng quảng cáo nào")
    print("| Quảng cáo | Đã chi | Kết quả | Kỳ vọng | Giá/kết quả | CTR link | Tần suất | Gợi ý |")
    print("|---|---|---|---|---|---|---|---|")
    for d in sorted(ds, key=lambda i: -i["chi"]):
        gia = tien(d["chi"] / d["ket_qua"]) if d["ket_qua"] else "-"
        ctr = f"{d['nhap'] / d['hien_thi'] * 100:.2f}%" if d["nhap"] is not None and d["hien_thi"] else "-"
        ts = f"{d['tan_suat']:.2f}" if d["tan_suat"] else "-"
        ten = d["ten"].replace("|", "/")
        print(f"| {ten} | {tien(d['chi'])} | {d['ket_qua']:.0f} | {d['chi'] / a.gia_muc_tieu:.1f} | {gia} | {ctr} | {ts} | {danh_gia(d['chi'], d['ket_qua'], a.gia_muc_tieu)} |")
    chi, kq = sum(d["chi"] for d in ds), sum(d["ket_qua"] for d in ds)
    print(f"\nTổng: chi {tien(chi)}, {kq:.0f} kết quả" + (f", {tien(chi / kq)} mỗi kết quả." if kq else "."))
    print("Chỉ là gợi ý. Đối chiếu chất lượng khách và đơn thật trước khi tắt hoặc tăng tiền.")
    print("Các dòng phải dùng cùng 1 loại kết quả, không trộn tin nhắn với đơn hàng.")


if __name__ == "__main__":
    main()
