from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html lang="fa" dir="rtl">

<head>
<meta charset="UTF-8">
<meta name="viewport"
content="width=device-width, initial-scale=1.0">

<title>یک پیام برای تو</title>

<style>

body {
    margin: 0;
    height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
    font-family: Tahoma;
    background: linear-gradient(
        135deg, #ffb6c1, #ffc0cb, #ffe4e1
    );
    overflow: hidden;
}

.card {
    background: rgba(255,255,255,0.85);
    padding: 45px 25px;
    border-radius: 30px;
    text-align: center;
    width: 80%;
    max-width: 400px;
    box-shadow: 0 10px 40px #d8709380;
    animation: appear 2s;
}

h1 {
    color: #e75480;
    font-size: 27px;
}

p {
    color: #b03060;
    font-size: 21px;
}

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(40px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

small {
    color: #d87093;
}

</style>
</head>

<body>

<div class="card">

    <h1>حواستو ده خودتو بشه خوشگله</h1>

    <p>از طرف: علیه</p>

    <small>فدایی داری</small>

</div>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

if __name__ == "__main__":
    app.run(debug=True)