import streamlit as st

def xor_encrypt_decrypt(data, key):
    """Encrypt or decrypt data using XOR cipher."""
    return ''.join(chr(ord(c) ^ key) for c in data)

def main():
    st.set_page_config(
        page_title="File Locker",
        page_icon="🔒",
        layout="centered"
    )
    
    st.title("🔒 File Locker")
    st.markdown("### Encrypt and Decrypt your text files using XOR cipher")
    
    # File upload
    uploaded_file = st.file_uploader(
        "Upload a text file (.txt)",
        type=['txt'],
        help="Select a .txt file to encrypt or decrypt"
    )
    
    # Key input
    key = st.number_input(
        "Enter encryption key (0-255)",
        min_value=0,
        max_value=255,
        value=0,
        step=1,
        help="Numeric key between 0 and 255"
    )
    
    # Action selection
    action = st.radio(
        "Choose an action:",
        ["Encrypt", "Decrypt"],
        horizontal=True
    )
    
    # Process button
    if st.button(f"🔐 {action} File", type="primary"):
        if uploaded_file is None:
            st.error("⚠️ Please upload a file first!")
        else:
            try:
                # Read file content
                file_content = uploaded_file.read().decode('utf-8')
                
                # Process the file
                with st.spinner(f"{action}ing file..."):
                    processed_content = xor_encrypt_decrypt(file_content, key)
                
                # Display success message
                st.success(f"✅ File {action.lower()}ed successfully!")
                
                # Download button
                st.download_button(
                    label=f"📥 Download {action.lower()}ed file",
                    data=processed_content,
                    file_name=f"{action.lower()}ed_{uploaded_file.name}",
                    mime="text/plain"
                )
                
                # Optional: Show preview (first 200 characters)
                with st.expander("Preview (first 200 characters)"):
                    preview = processed_content[:200]
                    if len(processed_content) > 200:
                        preview += "..."
                    st.text(preview)
                    
            except UnicodeDecodeError:
                st.error("❌ Error: Could not decode the file. Please ensure it's a valid text file.")
            except Exception as e:
                st.error(f"❌ An error occurred: {str(e)}")
    
    # Instructions
    st.markdown("---")
    with st.expander("ℹ️ How to use"):
        st.markdown("""
        1. **Upload** a text file (.txt)
        2. **Enter** a numeric key between 0 and 255
        3. **Choose** whether to Encrypt or Decrypt
        4. **Click** the button to process
        5. **Download** the result
        
        **Note:** Use the same key for encryption and decryption!
        """)

if __name__ == "__main__":
    main()

