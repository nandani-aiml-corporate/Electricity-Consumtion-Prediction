# Electricity-Consumption-Prediction
Electricity Consumption Prediction using Machine Learning
readme_content = """
# Electricity Consumption Prediction Using Machine Learning

## Project Overview
This project predicts household electricity consumption using
Machine Learning. It takes household information as input and
predicts electricity consumption in kWh.

The project uses Streamlit to provide an interactive dashboard.

## Technologies Used
- Python
- Machine Learning
- Scikit-learn
- Pandas
- NumPy
- Streamlit
- Google Colab

## Features
- Predict household electricity consumption.
- Enter temperature, hour, number of people and appliances.
- Select weekend status.
- View total predictions.
- View average and highest consumption.
- Visualize consumption through a line chart.
- View prediction history.
- Download prediction history as a CSV file.

## Project Files
- app.py: Streamlit application.
- model.pkl: Trained Machine Learning model.
- requirements.txt: Required Python libraries.
- README.md: Project documentation.

## How to Run the Project

1. Install Python.
2. Install the required libraries:

   pip install -r requirements.txt

3. Keep app.py and model.pkl in the same folder.
4. Run the application:

   streamlit run app.py

5. Open the local URL provided by Streamlit.

## Project Objective
The objective is to estimate household electricity
consumption using Machine Learning and present the
results through an interactive dashboard.

## Author
B.Tech Artificial Intelligence and Machine Learning Student
"""

with open("/content/README.md", "w") as file:
    file.write(readme_content)

print("README.md created successfully!")
