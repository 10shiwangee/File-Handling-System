import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="📁 File Handling System",
    page_icon="📂",
    layout="wide"
)

# ------------------ Custom CSS ------------------ #

st.markdown("""
<style>

.main {
    background-color:#f5f7fa;
}

.title{
    text-align:center;
    color:#1565C0;
    font-size:42px;
    font-weight:bold;
}

.subtitle{
    text-align:center;
    color:gray;
    font-size:18px;
}

.stButton>button{
    width:100%;
    border-radius:10px;
    height:3em;
    font-size:17px;
}

</style>
""", unsafe_allow_html=True)

# ------------------ Title ------------------ #

st.markdown("<p class='title'>📁 File Handling System</p>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Create • Read • Update • Delete Files</p>", unsafe_allow_html=True)

st.divider()

operation = st.sidebar.selectbox(
    "Choose Operation",
    (
        "Create File",
        "Read File",
        "Update File",
        "Delete File"
    )
)

# ------------------ Create ------------------ #

if operation == "Create File":

    st.header("📄 Create File")

    filename = st.text_input("Enter File Name")

    content = st.text_area("Enter File Content")

    if st.button("Create File"):

        path = Path(filename)

        if path.exists():
            st.error("❌ File already exists.")

        else:
            with open(path,"w") as file:
                file.write(content)

            st.success("✅ File Created Successfully!")

# ------------------ Read ------------------ #

elif operation == "Read File":

    st.header("📖 Read File")

    filename = st.text_input("Enter File Name")

    if st.button("Read File"):

        path = Path(filename)

        if path.exists():

            with open(path,"r") as file:
                data=file.read()

            st.success("File Loaded Successfully")

            st.text_area("File Content",data,height=250)

        else:

            st.error("❌ File Not Found")

# ------------------ Update ------------------ #

elif operation == "Update File":

    st.header("✏️ Update File")

    filename=st.text_input("Enter File Name")

    option=st.radio(
        "Select Operation",
        (
            "Rename File",
            "Append Content",
            "Overwrite Content"
        )
    )

    if option=="Rename File":

        new_name=st.text_input("New File Name")

        if st.button("Rename"):

            path=Path(filename)
            new_path=Path(new_name)

            if path.exists():

                if not new_path.exists():

                    path.rename(new_path)

                    st.success("✅ File Renamed Successfully")

                else:

                    st.warning("File already exists")

            else:

                st.error("File Not Found")

    elif option=="Append Content":

        text=st.text_area("Content to Append")

        if st.button("Append"):

            path=Path(filename)

            if path.exists():

                with open(path,"a") as file:
                    file.write("\n"+text)

                st.success("✅ Content Appended")

            else:

                st.error("File Not Found")

    elif option=="Overwrite Content":

        text=st.text_area("New Content")

        if st.button("Overwrite"):

            path=Path(filename)

            if path.exists():

                with open(path,"w") as file:
                    file.write(text)

                st.success("✅ File Overwritten")

            else:

                st.error("File Not Found")

# ------------------ Delete ------------------ #

elif operation=="Delete File":

    st.header("🗑️ Delete File")

    filename=st.text_input("Enter File Name")

    st.warning("This action cannot be undone.")

    if st.button("Delete File"):

        path=Path(filename)

        if path.exists():

            path.unlink()

            st.success("✅ File Deleted Successfully")

        else:

            st.error("❌ File Not Found")

st.divider()

st.caption("Made with ❤️ using Python & Streamlit")