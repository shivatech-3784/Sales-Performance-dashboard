from google.colab import files
import pandas as pd

# This code will prompt you to upload the file
uploaded = files.upload()

# Get the file name from the uploaded dictionary
file_name = next(iter(uploaded))

# Load the file into a pandas DataFrame
df = pd.read_csv(file_name)