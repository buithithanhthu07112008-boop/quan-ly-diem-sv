import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# 1. Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Tạo DataFrame và xử lý dữ liệu
data = {
    'Họ tên': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyên cần': [8.5, 9.0, 7.0, 9.5, 8.0, 6.5, 9.0, 7.5, 8.5, 9.5],
    'Giữa kỳ': [7.5, 8.0, 6.5, 9.0, 7.5, 6.0, 8.5, 7.0, 7.5, 9.0],
    'Cuối kỳ': [8.0, 8.5, 6.5, 9.0, 7.5, 5.5, 8.5, 7.0, 8.0, 9.5]
}
df = pd.DataFrame(data)

# Tính điểm tổng kết
df['Tổng kết'] = (0.2 * df['Chuyên cần'] + 0.3 * df['Giữa kỳ'] + 0.5 * df['Cuối kỳ']).round(2)

# Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("1. Bảng điểm tổng hợp")
st.dataframe(df, use_container_width=True, hide_index=True)

# 3. Hiển thị thông tin thống kê
st.subheader("2. Thống kê lớp học")
diem_tb = df['Tổng kết'].mean()
sv_max = df.loc[df['Tổng kết'].idxmax()]
sv_min = df.loc[df['Tổng kết'].idxmin()]
so_sv_dat = (df['Tổng kết'] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
    st.info(f"**Cao nhất:** {sv_max['Họ tên']} ({sv_max['Tổng kết']} điểm)")
with col2:
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat} / {len(df)} SV")
    st.warning(f"**Thấp nhất:** {sv_min['Họ tên']} ({sv_min['Tổng kết']} điểm)")

# 4. Selectbox tra cứu từng sinh viên
st.subheader("3. Tra cứu điểm chi tiết sinh viên")
selected_sv = st.selectbox("Chọn một sinh viên:", df['Họ tên'])

sv_info = df[df['Họ tên'] == selected_sv].iloc[0]
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv_info['Chuyên cần'])
c2.metric("Giữa kỳ", sv_info['Giữa kỳ'])
c3.metric("Cuối kỳ", sv_info['Cuối kỳ'])
c4.metric("Tổng kết", sv_info['Tổng kết'])
c5.metric("Xếp loại", sv_info['Xếp loại'])

# 5. Biểu đồ cột điểm tổng kết
st.subheader("4. Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df['Họ tên'], df['Tổng kết'], color='#5D9CEC')
ax.invert_yaxis()
ax.set_title('Điểm tổng kết của 10 sinh viên', fontweight='bold')
ax.set_xlabel('Điểm tổng kết')
ax.set_ylabel('Họ và tên')
ax.set_xlim(0, 10)
ax.grid(axis='x', linestyle='--', alpha=0.5)

for index, value in enumerate(df['Tổng kết']):
    ax.text(value + 0.15, index, str(value), va='center', fontsize=9)

st.pyplot(fig)
# 6. Thông tin người tạo ứng dụng ở cuối trang (cỡ chữ nhỏ)
st.divider()
st.caption("Bùi Thị Thanh Thư - MSSV:051308007529")
