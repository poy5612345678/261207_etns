from flask import Flask, render_template

# 서버는 화면(HTML/JS/CSS)만 전달합니다.
# 할 일 데이터는 브라우저 localStorage에 저장되므로 서버에 파일을 쓰지 않습니다.
# (Vercel 같은 서버리스 환경은 파일 시스템이 읽기 전용이라 파일 저장 시 500 에러가 납니다.)
app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
