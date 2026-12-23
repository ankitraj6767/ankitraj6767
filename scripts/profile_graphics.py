"""Shared, self-contained SVG styling for the profile dashboards."""


def panel(width, height):
    return f"""<defs>
<linearGradient id="night" x2="1" y2="1">
  <stop stop-color="#091123"/><stop offset=".55" stop-color="#142541"/><stop offset="1" stop-color="#091123"/>
</linearGradient>
<linearGradient id="rim" x2="1" y2="1">
  <stop stop-color="#829cba"/><stop offset=".4" stop-color="#223d5b"/><stop offset="1" stop-color="#415777"/>
</linearGradient>
<linearGradient id="bevel" x2="0" y2="1">
  <stop stop-color="white" stop-opacity=".65"/><stop offset=".36" stop-color="white" stop-opacity=".06"/>
  <stop offset=".7" stop-color="#001027" stop-opacity=".08"/><stop offset="1" stop-color="#001027" stop-opacity=".50"/>
</linearGradient>
</defs>
<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="22" fill="url(#night)" stroke="url(#rim)" stroke-width="2"/>"""


def bar(x, y, width, height, color, radius=0):
    shape = f'x="{x:.2f}" y="{y}" width="{width:.2f}" height="{height}" rx="{radius}"'
    return f'<rect {shape} fill="{color}"/><rect {shape} fill="url(#bevel)"/>'
