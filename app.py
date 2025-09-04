from flask import Flask, request, render_template_string
import os

app = Flask(__name__)

UPLOAD_FOLDER = '/app/uploads'  # This will be mapped to Docker volume
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

html = """
<h2>Upload a File</h2>
<form method="POST" enctype="multipart/form-data">
  <input type="file" name="file"/>
  <input type="submit"/>
</form>
<ul>
{% for f in files %}
  <li>{{ f }}</li>
{% endfor %}
</ul>
"""

@app.route("/", methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        f = request.files['file']
        f.save(os.path.join(app.config['UPLOAD_FOLDER'], f.filename))
    files = os.listdir(app.config['UPLOAD_FOLDER'])
    return render_template_string(html, files=files)

if __name__ == "__main__":
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    app.run(host='0.0.0.0', port=5000)

