import json
from jinja2 import Template
import os

# Load context from context.json
with open('context.json', 'r') as f:
    upstream_data = json.load(f)

# Extract newsletter from upstream_data
newsletter = upstream_data.get('newsletter', '')

# Define HTML template
html_template = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Newsletter</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 20px;
        }
        h1 {
            color: #00698f;
        }
        p {
            margin-bottom: 20px;
        }
    </style>
</head>
<body>
    <h1>Newsletter</h1>
    <p>{{ newsletter }}</p>
</body>
</html>
'''

# Render HTML template with newsletter
template = Template(html_template)
html = template.render(newsletter=newsletter)

# Save HTML to newsletter.html
with open('newsletter.html', 'w') as f:
    f.write(html)

# Print success message
print('HTML generated successfully')