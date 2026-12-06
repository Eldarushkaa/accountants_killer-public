import flask as fk
import pscripts as p


app = fk.Flask(__name__)


@app.route('/')
def index():
    return fk.render_template('index.html')


@app.route('/', methods=['POST'])
def getvalue():
    file = fk.request.files['filename']
    if not file.filename:
        return "Choose a PDF file.", 400
    text = p.read_pdf(file.stream)
    data = p.make_table(text)
    return fk.render_template('pass.html', test_arg=data)


if __name__ == '__main__':
    app.run(debug=True)
