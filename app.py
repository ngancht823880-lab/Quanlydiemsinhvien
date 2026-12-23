import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang web
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# Tiêu đề Web App
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo dữ liệu từ code của bạn
nguoi1 = ["Vy", 7, 8, 10]
nguoi2 = ["Nhi", 9, 8, 7]
nguoi3 = ["Ngân", 8, 6.5, 8]
nguoi4 = ["Ngọc", 6, 9, 7.5]
nguoi5 = ["Đạt", 3.8, 6, 5.6]
nguoi6 = ["Duy", 10, 8, 9]
nguoi7 = ["Nguyên", 10, 10, 9]
nguoi8 = ["Anh", 7, 6.5, 7.5]
nguoi9 = ["Hiếu", 4.5, 6.5, 5]
nguoi10 = ["Huy", 10, 8.5, 7]
ds = [nguoi1, nguoi2, nguoi3, nguoi4, nguoi5, nguoi6, nguoi7, nguoi8, nguoi9, nguoi10]

# 2. Tạo DataFrame và tính điểm tổng kết
df = pd.DataFrame(ds, columns=["Họ và tên", "Điểm chuyên cần", "Điểm giữa kì", "Điểm cuối kì"])
df["Tong_ket"] = (
    df["Điểm chuyên cần"] * 0.2
    + df["Điểm giữa kì"] * 0.3
    + df["Điểm cuối kì"] * 0.5
).round(2)

# 3. Xếp loại sinh viên và thêm cột Xep_loai vào DataFrame
def xep_loai(dtk):
    if dtk >= 8.5:
        return "Giỏi"
    elif dtk >= 7:
        return "Khá"
    elif dtk >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Hiển thị bảng điểm 10 sinh viên
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# 4. Thống kê
st.subheader("Thống kê chung")
dtb = round(df["Tong_ket"].mean(), 2)
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

col1, col2 = st.columns(2)
col1.metric("Điểm trung bình lớp", f"{dtb}")
col2.metric("Số sinh viên đạt (>= 5)", f"{so_sv_dat}/10")

st.write(f"**Sinh viên cao điểm nhất:** {sv_cao_nhat['Họ và tên']} - {sv_cao_nhat['Tong_ket']} điểm")
st.write(f"**Sinh viên thấp điểm nhất:** {sv_thap_nhat['Họ và tên']} - {sv_thap_nhat['Tong_ket']} điểm")

# Selectbox chọn xem chi tiết 1 sinh viên
st.subheader("Tra cứu điểm sinh viên")
ten_sv = st.selectbox("Chọn một sinh viên:", df["Họ và tên"])
sv = df[df["Họ và tên"] == ten_sv].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv["Điểm chuyên cần"])
c2.metric("Giữa kì", sv["Điểm giữa kì"])
c3.metric("Cuối kì", sv["Điểm cuối kì"])
c4.metric("Tổng kết", sv["Tong_ket"])
c5.metric("Xếp loại", sv["Xep_loai"])

# 5. Trực quan hóa bằng Matplotlib
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Họ và tên"], df["Tong_ket"], color="#4da3ff")
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT SINH VIÊN")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
plt.xticks(rotation=45)
st.pyplot(fig)

# Họ tên và MSSV ở cuối trang (kích thước chữ nhỏ)
st.markdown("---")
st.caption("Người thực hiện: [Lê Nguyễn Thảo Nguyên] - MSSV: [082308007972]")
