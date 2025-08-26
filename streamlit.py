import streamlit as st
from classify import classify
import pandas as pd

# Title of the app
st.title("Log Message Classifier")
st.write("Upload a CSV file containing log messages to classify them.")

# File uploader widget
uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:
    try:
        # Read the uploaded CSV
        df = pd.read_csv(uploaded_file)

        # Check if required columns are present
        if "source" not in df.columns or "log_message" not in df.columns:
            st.error("The CSV must contain 'source' and 'log_message' columns.")
        else:
            # Perform classification
            df["target_label"] = classify(list(zip(df["source"], df["log_message"])))

            # Display the dataframe
            st.write("Here is the classified data:")
            st.dataframe(df)

            # Provide download option for the modified file
            output_file = df.to_csv(index=False)
            st.download_button(
                label="Download Classified File",
                data=output_file,
                file_name="classified_logs.csv",
                mime="text/csv"
            )

    except Exception as e:
        st.error(f"An error occurred: {e}")
else:
    st.info("Please upload a CSV file to proceed.")