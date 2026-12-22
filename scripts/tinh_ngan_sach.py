#!/usr/bin/env python3
"""Tính giá tối đa mỗi khách để lại số và số nhóm quảng cáo nên mở."""
import argparse
import math


def tinh(lai_gop, ty_le_chot, phan_cho_ads, ngan_sach_thang, moc_hoc=50):
    if lai_gop <= 0 or ngan_sach_thang <= 0 or moc_hoc <= 0:
        raise ValueError("Lãi gộp, ngân sách và mốc học phải lớn hơn 0")
    if not 0 < ty_le_chot <= 100 or not 0 < phan_cho_ads <= 100:
        raise ValueError("Tỷ lệ chốt và phần cho quảng cáo phải trong khoảng 0 đến 100")
    gia_don = lai_gop * phan_cho_ads / 100
    gia_khach = gia_don * ty_le_chot / 100
    ngay = ngan_sach_thang / 30
    ngay_moi_nhom = gia_khach * moc_hoc / 7
    khach = ngan_sach_thang / gia_khach
    return {
        "gia_don": gia_don, "gia_khach": gia_khach, "ngay": ngay,
        "ngay_moi_nhom": ngay_moi_nhom, "khach": khach,
        "don": khach * ty_le_chot / 100,
        "du_nhom": math.floor(ngay / ngay_moi_nhom + 1e-9),
    }


def tien(x):
    return f"{x:,.0f}".replace(",", ".") + " đ"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--lai-gop", type=float, required=True, help="Lãi gộp mỗi đơn, đồng")
    p.add_argument("--ty-le-chot", type=float, required=True, help="Phần trăm khách để lại số rồi mua")
    p.add_argument("--phan-cho-ads", type=float, default=40, help="Phần trăm lãi gộp chấp nhận chi cho quảng cáo (mặc định 40, tự chỉnh)")
    p.add_argument("--ngan-sach-thang", type=float, required=True, help="Ngân sách 30 ngày, đồng")
    p.add_argument("--moc-hoc", type=float, default=50, help="Số kết quả mỗi 7 ngày cho 1 nhóm (mặc định 50)")
    a = p.parse_args()
    try:
        r = tinh(a.lai_gop, a.ty_le_chot, a.phan_cho_ads, a.ngan_sach_thang, a.moc_hoc)
    except ValueError as e:
        p.error(str(e))
    print(f"Giá tối đa mỗi đơn:            {tien(r['gia_don'])}")
    print(f"Giá tối đa mỗi khách để lại số: {tien(r['gia_khach'])}")
    print(f"Ngân sách mỗi ngày:            {tien(r['ngay'])}")
    print(f"Nếu đạt đúng giá tối đa:       {r['khach']:.0f} khách, {r['don']:.0f} đơn trong 30 ngày")
    print(f"1 nhóm cần khoảng:             {tien(r['ngay_moi_nhom'])}/ngày để đạt mốc học")
    if r["du_nhom"] >= 1:
        print(f"Nên mở:                        tối đa {r['du_nhom']} nhóm quảng cáo")
    else:
        print("Nên mở:                        1 nhóm. Ngân sách chưa đủ mốc học, kết quả có thể dao động nhiều.")
    print("Đây là mức chịu được theo số bạn nhập, không phải dự báo giá thực tế của Meta.")


if __name__ == "__main__":
    main()
