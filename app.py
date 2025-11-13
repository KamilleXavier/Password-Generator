from flask import Flask, render_template, request
import secrets, string, sys

app = Flask(__name__)

def generate_password(length=16, use_lower=True, use_upper=True, use_digits=True, use_symbols=True, avoid_ambiguous=True):
    if length < 4 and (use_lower + use_upper + use_digits + use_symbols) > length:
        raise ValueError("Tamanho muito pequeno para incluir todos os tipos de caracteres.")

    pools = []
    mandatory_chars = []
    ambiguous = {'l','I','1','O','0'}

    if use_lower:
        lower = set(string.ascii_lowercase)
        if avoid_ambiguous: lower -= ambiguous
        lower = ''.join(sorted(lower))
        pools.append(lower)
        mandatory_chars.append(secrets.choice(lower))

    if use_upper:
        upper = set(string.ascii_uppercase)
        if avoid_ambiguous: upper -= ambiguous
        upper = ''.join(sorted(upper))
        pools.append(upper)
        mandatory_chars.append(secrets.choice(upper))

    if use_digits:
        digits = set(string.digits)
        if avoid_ambiguous: digits -= ambiguous
        digits = ''.join(sorted(digits))
        pools.append(digits)
        mandatory_chars.append(secrets.choice(digits))

    if use_symbols:
        safe_symbols = "!@#$%^&*()-_=+[]{}<>?/"
        pools.append(safe_symbols)
        mandatory_chars.append(secrets.choice(safe_symbols))

    combined = ''.join(pools)
    password_chars = list(mandatory_chars)
    remaining = length - len(password_chars)
    for _ in range(remaining):
        password_chars.append(secrets.choice(combined))

    sys_random = secrets.SystemRandom()
    sys_random.shuffle(password_chars)
    return ''.join(password_chars)

@app.route("/", methods=["GET", "POST"])
def index():
    password = ""
    if request.method == "POST":
        length = int(request.form.get("length", 12))
        use_lower = "lower" in request.form
        use_upper = "upper" in request.form
        use_digits = "digits" in request.form
        use_symbols = "symbols" in request.form
        avoid_ambiguous = "avoid" in request.form
        password = generate_password(length, use_lower, use_upper, use_digits, use_symbols, avoid_ambiguous)
    return render_template("index.html", password=password)

if __name__ == "__main__":
    app.run(debug=True)
