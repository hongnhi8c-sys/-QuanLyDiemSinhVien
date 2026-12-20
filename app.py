import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN-")
st.write("Ứng dụng quản lý và thống kê kết quả học tập sinh viên")
data = {
    "Ho_va_ten": [
        "Bùi Thị Hồng Nhi",
        "Trần Quốc Bảo",
        "Lê Thị Thùy Chi",
        "Phạm Hoàng Hải",
        "Hoàng Ngọc Hà",
        "Đặng Duy Khiêm",
        "Vũ Phương Linh",
        "Bùi Lê Công Quý",
        "Đỗ Mỹ Duyên",
        "Nguyễn Xuân Trúc"
    ],
    "Chuyen_can": [9, 8, 10, 7, 9, 8, 10, 9, 7, 8],
    "Giua_ky": [8, 7, 9, 5, 8, 9, 8, 8, 6, 9],
    "Cuoi_ky": [9, 8, 9, 3, 8, 9, 9, 8, 7, 10]
}
df = pd.DataFrame(data)
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2 +
    df["Giua_ky"] * 0.3 +
    df["Cuoi_ky"] * 0.5
).round(2)
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)
st.header("1. Bảng điểm sinh viên")

bang_diem = df.rename(columns={
    "Ho_va_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(bang_diem, use_container_width=True)
st.header("2. Thống kê kết quả học tập")

diem_tb = df["Tong_ket"].mean()

sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]

so_sv_dat = (df["Tong_ket"] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", round(diem_tb, 2))

col2.metric(
    "Điểm cao nhất",
    sv_cao_nhat["Tong_ket"]
)

col3.metric(
    "Điểm thấp nhất",
    sv_thap_nhat["Tong_ket"]
)

col4.metric("Số sinh viên đạt", so_sv_dat)

st.write(
    "Sinh viên có điểm cao nhất:",
    sv_cao_nhat["Ho_va_ten"]
)

st.write(
    "Sinh viên có điểm thấp nhất:",
    sv_thap_nhat["Ho_va_ten"]
)
st.header("3. Tra cứu thông tin sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_va_ten"]
)

sv = df[df["Ho_va_ten"] == ten_sv].iloc[0]

st.subheader("Thông tin sinh viên được chọn")

st.write("Họ tên:", sv["Ho_va_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])
st.header("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(12, 6))

ax.bar(
    df["Ho_va_ten"],
    df["Tong_ket"],
    color="skyblue"
)

ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ và tên sinh viên")
ax.set_ylabel("Điểm tổng kết")

ax.set_ylim(0, 10)
ax.tick_params(axis="x", rotation=45)

ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

st.pyplot(fig)
plt.close(fig)
st.markdown("---")

st.markdown(
    """
    <div style='text-align:center; color:gray; font-size:12px;'>
        Người thực hiện: Bùi Thị Hồng Nhi<br>
        MSSV: 051308001927
    </div>
    """,
    unsafe_allow_html=True
)