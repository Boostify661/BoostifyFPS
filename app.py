import streamlit as st
import ffmpeg
import os
import subprocess

# واجهة التطبيق
st.set_page_config(page_title="AI Video Pro", layout="centered")
st.title("🎬 أداة تحسين الجودة والـ Blur الاحترافية")
st.write("ارفع الفيديو الخاص بك وسيقوم الذكاء الاصطناعي بمعالجته فوراً.")

# رفع الملف
uploaded_file = st.file_uploader("اختر فيديو...", type=["mp4", "mov", "avi"])

if uploaded_file is not None:
    # حفظ الملف المرفوع مؤقتاً
    with open("temp_input.mp4", "wb") as f:
        f.write(uploaded_file.read())
    
    st.info("جاري المعالجة... قد يستغرق ذلك وقتاً حسب حجم الفيديو.")
    
    # تنفيذ أوامر FFmpeg والتحسين (نفس اللي طلبتها)
    # الفلتر: تحسين وضوح + تنعيم + Blur خفيف
    try:
        input_file = "temp_input.mp4"
        output_file = "enhanced_output.mp4"
        
        # أمر المعالجة
        cmd = [
            'ffmpeg', '-i', input_file,
            '-vf', 'unsharp=5:5:1.0:5:5:0.0,boxblur=1:1,scale=1920:-1', 
            '-c:v', 'libx264', '-crf', '18', '-preset', 'fast',
            output_file, '-y'
        ]
        
        subprocess.run(cmd, check=True)
        
        # عرض الفيديو بعد المعالجة
        st.success("تمت المعالجة بنجاح! ✅")
        with open(output_file, "rb") as file:
            st.video(file)
            st.download_button(label="تحميل الفيديو المعدل", data=file, file_name="pro_video.mp4")
            
    except Exception as e:
        st.error(f"حدث خطأ: {e}")
