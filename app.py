from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator
import mysql.connector

app = Flask(__name__)

# ==========================
# DATABASE CONNECTION
# ==========================

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Nitheesh@2006",
    database="translator_db"
)

cursor = db.cursor()

# ==========================
# HOME PAGE
# ==========================

@app.route('/')
def home():
    return render_template('index.html')


# ==========================
# TRANSLATE API
# ==========================

@app.route('/translate', methods=['POST'])
def translate():

    try:

        data = request.get_json()

        text = data['text']
        source = data['source']
        target = data['target']

        if not text.strip():
            return jsonify({
                "translation": "Please enter text."
            })

        # Auto detect language if selected
        translator = GoogleTranslator(
            source='auto' if source == 'auto' else source,
            target=target
        )

        translated_text = translator.translate(text)

        # Save to database
        sql = """
        INSERT INTO translations
        (
            source_text,
            translated_text,
            source_lang,
            target_lang
        )
        VALUES (%s,%s,%s,%s)
        """

        values = (
            text,
            translated_text,
            source,
            target
        )

        cursor.execute(sql, values)
        db.commit()

        return jsonify({
            "translation": translated_text
        })

    except Exception as e:

        return jsonify({
            "translation": f"Error: {str(e)}"
        })


# ==========================
# HISTORY PAGE API
# ==========================

@app.route('/history')
def history():

    cursor.execute("""
        SELECT
        id,
        source_text,
        translated_text,
        source_lang,
        target_lang,
        created_at
        FROM translations
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    history_data = []

    for row in rows:

        history_data.append({

            "id": row[0],
            "source_text": row[1],
            "translated_text": row[2],
            "source_lang": row[3],
            "target_lang": row[4],
            "created_at": str(row[5])

        })

    return jsonify(history_data)


# ==========================
# RUN APPLICATION
# ==========================

if __name__ == "__main__":
    app.run(debug=True)