import os

# Example icon path:
icon_path = os.path.join(os.path.dirname(__file__), "static", "icons", icon)
st.image(icon_path, width=60)
