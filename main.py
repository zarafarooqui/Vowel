from flask import Flask, render_template, request
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def calculate():
    number_of_vowels = None
    input_text = None

    if request.method == 'POST' and 'input_str' in request.form:
        input_text = request.form.get('input_str')

        number_of_vowels = 0
        input_string_lower = input_text.lower()

        for i in input_string_lower:
            if i in ['a', 'e', 'i', 'o', 'u']:
                number_of_vowels += 1

    return render_template(
        'index.html',
        result=number_of_vowels,
        text=input_text
    )

if __name__ == "__main__":
    app.run(debug=True)

