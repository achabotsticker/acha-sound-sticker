from flask import Flask, request, send_file, render_template_string
from PIL import Image
from io import BytesIO

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Acha Sound Sticker</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            background: #21152f;
            color: white;
            font-family: Arial;
            text-align: center;
            padding: 30px 15px;
        }
        .box {
            background: #38244c;
            padding: 25px;
            border-radius: 20px;
            max-width: 400px;
            margin: auto;
        }
        button {
            background: #e879cf;
            border: 0;
            padding: 13px 25px;
            border-radius: 12px;
            margin-top: 15px;
            color: white;
        }
        input { margin-top: 20px; }
    </style>
</head>
<body>
    <div class="box">
        <h1>💗 ACHA SOUND STICKER</h1>
        <p>Upload foto untuk membuat stiker!</p>
        <form action="/stiker" method="POST"
              enctype="multipart/form-data">
            <input type="file" name="foto"
                   accept="image/*" required>
            <br>
            <button type="submit">BUAT STIKER</button>
        </form>
        <p>Made with love by Acha 💗</p>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

@app.route("/stiker", methods=["POST"])
def stiker():
    file = request.files.get("foto")

    if not file:
        return "Pilih foto terlebih dahulu!", 400

    try:
        image = Image.open(file.stream)
        image.load()
        image = image.convert("RGBA")
        image.thumbnail((512, 512))

        output = BytesIO()
        image.save(output, format="WEBP", quality=85)
        output.seek(0)

        return send_file(
            output,
            mimetype="image/webp",
            as_attachment=True,
            download_name="acha-sticker.webp"
        )

    except Exception:
        return "Foto tidak dapat diproses.", 400

@app.errorhandler(413)
def too_large(error):
    return "Ukuran file maksimal 10 MB.", 413

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
