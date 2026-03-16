import matplotlib
matplotlib.use('Agg')

import pandas as pd
import plotly.express as px

file_path = '/mnt/d/bubble_plot/sunbrust/Nutritional values.xlsx'
sheet_name = "Nutrition"

df = pd.read_excel(file_path, sheet_name=sheet_name)

# Keep all leaf nodes: rows with a Type/Category or a Subtype
df = df[df['Subtype'].notna() | df['Type/Category'].notna()]

df['Value'] = df['Value'].replace('%', '', regex=True).astype(float)

fig = px.sunburst(
    df,
    path=['Nutrition', 'Type/Category', 'Subtype'],
    values='Value',
    color='Nutrition',
    hover_data={'Value': True, 'Type/Category': True, 'Subtype': True},
    title='Nutrition'
)

fig.update_traces(insidetextorientation='radial')
fig.write_image("Nutrition.png", scale=3)
fig.write_html("Nutrition.html")
