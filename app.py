import streamlit as st
import pypdf
import re

st.set_page_config(
    page_title="CampusMind",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 CampusMind")
st.write("AI-Powered University Information System")

st.divider()

st.subheader("📄 Upload Academic Documents")

uploaded_files = st.file_uploader(
    "Upload your PDF files",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:

    for file in uploaded_files:

        st.divider()
        st.success(f"Uploaded: {file.name}")

        reader = pypdf.PdfReader(file)

        full_text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                full_text += page_text + "\n"

        if full_text.strip():

            # Clean text
            lines = [
                line.strip()
                for line in full_text.splitlines()
                if line.strip()
            ]

            # 1. PDF SUMMARY
            st.header("📖 PDF Summary")

            sentences = re.split(
                r'(?<=[.!?])\s+',
                " ".join(lines)
            )

            summary = " ".join(sentences[:5])

            st.write(summary if summary else
                     "Summary could not be generated.")

            # 2. IMPORTANT POINTS
            st.header("⭐ Important Points")

            important_words = [
                "important", "notice", "must", "required",
                "deadline", "submit", "eligibility",
                "qualification", "salary", "joining",
                "exam", "result", "application"
            ]

            important_points = []

            for line in lines:
                if any(word in line.lower()
                       for word in important_words):
                    if line not in important_points:
                        important_points.append(line)

            if important_points:
                for point in important_points[:10]:
                    st.markdown(f"- {point}")
            else:
                st.info("No specific important points found.")

            # 3. NOTES
            st.header("📝 Notes")

            notes = [
                line for line in lines
                if len(line) > 35
            ]

            if notes:
                for note in notes[:10]:
                    st.markdown(f"- {note}")
            else:
                st.info("No notes found.")

            # 4. IMPORTANT DATES
            st.header("📅 Important Dates")

            date_pattern = (
                r'\b(?:'
                r'\d{1,2}[/-]\d{1,2}[/-]\d{2,4}'
                r'|'
                r'\d{1,2}\s+'
                r'(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|'
                r'Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|'
                r'Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|'
                r'Nov(?:ember)?|Dec(?:ember)?)'
                r'\s+\d{2,4}'
                r')\b'
            )

            dates = re.findall(date_pattern, full_text, re.I)

            if dates:
                for date in dict.fromkeys(dates):
                    st.markdown(f"- {date}")
            else:
                st.info("No dates found in this PDF.")

        else:
            st.warning("No readable text found in this PDF.")

else:
    st.info("Please upload a PDF to get started.")