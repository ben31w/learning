# Source - https://stackoverflow.com/a/73920134
# Posted by joshyewa, modified by community. See post 'Timeline' for change history
# Retrieved 2026-02-03, License - CC BY-SA 4.0

import plotly.express as px

df = px.data.iris()

fig = px.scatter(df,
                 x = 'sepal_length',
                 y = 'petal_length',
                 color = 'species', 
                 facet_col= 'species',
                 template = 'plotly_dark'
                 )

fig.show()
