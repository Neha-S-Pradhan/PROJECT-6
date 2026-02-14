from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

file_path = "Final_Report.pdf"

doc = SimpleDocTemplate(file_path, pagesize=A4)
styles = getSampleStyleSheet()
story = []

story.append(Paragraph("Rossmann Store Sales Prediction – Final Report", styles['Title']))
story.append(Spacer(1,12))

story.append(Paragraph("Name: Neha Pradhan", styles['BodyText']))
story.append(Spacer(1,12))

sections = [
    ("Introduction", "This project forecasts daily sales for Rossmann stores using ML and Deep Learning."),
    ("Data Description", "Datasets: train.csv, test.csv, store.csv merged on Store column."),
    ("EDA Insights", "Promotions boost sales, holidays create spikes, store types differ, time-series trends exist."),
    ("Feature Engineering", "Created Year, Month, WeekOfYear, IsWeekend and handled missing values."),
    ("ML Model", "RandomForest pipeline with scaling + encoding. RMSE logged using MLflow."),
    ("Deep Learning (LSTM)", "LSTM trained on aggregated daily sales sequences for forecasting."),
    ("Confidence Intervals", "Prediction uncertainty estimated using residual-based intervals."),
    ("Deployment", "Streamlit app provides interactive sales prediction interface."),
    ("Conclusion", "End-to-end forecasting system delivered successfully.")
]

for title, text in sections:
    story.append(Paragraph(title, styles['Heading2']))
    story.append(Paragraph(text, styles['BodyText']))
    story.append(Spacer(1,10))

doc.build(story)

print("✅ Final_Report.pdf created successfully!")
