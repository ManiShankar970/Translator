import streamlit as st
from googletrans import Translator

# Initialize the translator
translator = Translator()

def translate_text(text):
    # Translate text from English to Telugu
    translation = translator.translate(text, src='en', dest='te')
    return translation.text

# Streamlit app
def main():
    st.title("English to Telugu Translator")

    # Input text
    input_text = st.text_area("Enter text in English:", height=150)

    if st.button("Translate"):
        if input_text:
            # Get the translation
            translated_text = translate_text(input_text)
            st.subheader("Translated Text in Telugu:")
            st.write(translated_text)
        else:
            st.warning("Please enter some text to translate.")

if __name__ == "__main__":
    main()
