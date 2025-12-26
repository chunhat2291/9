import streamlit as st

# 1. Gọi thư viện streamlit
# 2. (Dòng trống)

## BƯỚC 1: Hiển thị ảnh lên trang web
# 3. Tạo thanh bên
with st.sidebar:
    # 4. Lấy ảnh theo đường dẫn
    image = 'abcxyz.png'
    
    # 5. Đưa ảnh lên trang web
    st.image(image, caption='Son Tung MTP') 
    
    # 6. Hiển thị thông tin khác
    st.write('Họ và tên: Nguyen Thanh Tung')
    
    # 7. 
    st.write('Nghệ danh: Son Tung MTP')
    
    # 8.
    st.write('Nguyen Thanh Tung la nhạc sĩ người Việt Nam.')
# 9. (Dòng trống)

## BƯỚC 2: Hiển thị audio play với bài hát đã chuẩn bị từ trước
# 10. Tạo tiêu đề
st.title('Bài hát yêu thích')

# 11. Tên bài hát
st.write('Nơi này có anh')

# 12. Lấy audio theo đường dẫn
# Mở file ở chế độ đọc nhị phân ('rb')
audio = open('Nơi Này Có Anh.mp3', 'rb')

# 13. Đưa audio lên trang web
st.audio(audio, format='audio/mp3')

# 14. (Dòng trống)

## BƯỚC 3: Hiển thị video đã chuẩn bị từ trước
# 15. Tạo tiêu đề
st.title('MV yêu thích')

# 16. Tên MV
st.write('Nơi này có anh')

# 17. Lấy video theo đường dẫn
video = 'https://youtu.be/FN7ALfpGxiI?si=IvFUXa7hxs0xRu8u'

# 18. Đưa video lên trang web
st.video(video, format='video/mp4')