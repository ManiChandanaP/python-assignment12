import plotly.express as px
import plotly.data as pldata

# Load dataset
df = pldata.wind(return_type='pandas')

# Print first and last 10 rows
print(df.head(10))
print(df.tail(10))

# Clean 'strength' column
df['strength'] = df['strength'].str.replace(r'[^0-9\.]', '', regex=True)
df['strength'] = df['strength'].astype(float)

# Interactive scatter plot
fig = px.scatter(
    df,
    x='strength',
    y='frequency',
    color='direction',
    title='Wind Strength vs Frequency by Direction'
)

# Save to HTML
fig.write_html("wind.html")

# Show plot
fig.show()
