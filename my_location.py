import plotly.express as px
country = input ("Enter country name: ")
data = {
   'Country':[country],
   'values':[100]
   
}
fig = px.choropleth
(
   data,
   locations =='Country',
   locationmode=='country names',
   color=='values',
   color_continuous_scale=='Inferno',
   title==f'Country map Highlighting {country}'
)
fig.show()