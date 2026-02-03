# Source - https://stackoverflow.com/a/69741932
# Posted by Rob Raymond, modified by community. See post 'Timeline' for change history
# Retrieved 2026-02-03, License - CC BY-SA 4.0

import plotly.graph_objects as go
import plotly.express as px

x_list = [1, 2, 3, 4, 5, 6]
y_list = [5, 1, 1, 4, 1, 3]
color_list = [0, 2, 0, 2, 2, 1]

print(f"x_list:     {x_list}")
print(f"y_list:     {y_list}")
print(f"color_list: {color_list}")
print(f"Scatter x vals:     {[x_list[tn : tn + 2] for tn in range(len(x_list))]}")
print(f"Scatter y vals:     {[y_list[tn : tn + 2] for tn in range(len(x_list))]}")
print(f"Scatter color vals: {[px.colors.qualitative.Plotly[color_list[tn]] for tn in range(len(x_list))]}")


go.Figure(
    [
        # args for Scatter are elements and sub-lists, not the full lists.
        # x sub-lists [1,2], [2,3], ... [5,6], [6]
        # y sub-lists [5,1], [1,1], ... [2,1], [1]
        # color-elements #HEX0, #HEX2, ... HEX2, HEX1
        go.Scatter(
            x=x_list[tn : tn + 2],
            y=y_list[tn : tn + 2],
            # line_shape="hv",
            line_color=px.colors.qualitative.Plotly[color_list[tn]],
            showlegend=False,
        )
        for tn in range(len(x_list))
    ]
).show()
