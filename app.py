from flask import Flask, render_template, request, send_from_directory, redirect
from PIL import Image
from pillow_heif import register_heif_opener
import os

app = Flask(__name__)
register_heif_opener()

# Folder untuk menyimpan hasil upload dan convert
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        files = request.files.getlist('file')
        png_files = []

        for file in files:
            if file.filename == '':
                continue

            if file and file.filename.lower().endswith('.heic'):
                heic_path = os.path.join(UPLOAD_FOLDER, file.filename)
                file.save(heic_path)

                try:
                    image = Image.open(heic_path)
                    png_filename = f"{os.path.splitext(file.filename)[0]}.png"
                    png_path = os.path.join(UPLOAD_FOLDER, png_filename)
                    image.save(png_path, format="PNG")
                    png_files.append(png_filename)
                except Exception as e:
                    print("Gagal convert:", e)
                    continue  # skip kalau error
            else:
                continue  # skip kalau bukan .heic

        return render_template("index.html", png_files=png_files)

    return render_template("index.html", png_files=[])

@app.route('/jpg-to-png', methods=['GET', 'POST'])
def jpg_to_png():
    if request.method == 'POST':
        files = request.files.getlist('file')
        converted_files = []

        for file in files:
            if file.filename == '':
                continue

            if file and file.filename.lower().endswith(('.jpg', '.jpeg')):
                jpg_path = os.path.join(UPLOAD_FOLDER, file.filename)
                file.save(jpg_path)

                try:
                    image = Image.open(jpg_path)
                    png_filename = f"{os.path.splitext(file.filename)[0]}_converted.png"
                    png_path = os.path.join(UPLOAD_FOLDER, png_filename)
                    image.save(png_path, format="PNG")
                    converted_files.append(png_filename)
                except Exception as e:
                    print("Gagal convert JPG:", e)
                    continue

        return render_template("jpg_to_png.html", converted_files=converted_files)

    return render_template("jpg_to_png.html", converted_files=[])

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

if __name__ == '__main__':
    app.run(debug=True)
