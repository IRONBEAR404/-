from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/causes')
def causes():
    causes_list = [
        "Сжигание ископаемого топлива (уголь, нефть, газ) выделяет CO₂",
        "Вырубка лесов - уничтожение деревьев, которые поглощают CO₂",
        "Сельское хозяйство и животноводство производят метан",
        "Промышленные предприятия и заводы",
        "Транспорт (машины, самолёты, корабли)"
    ]
    return render_template('causes.html', causes=causes_list)

@app.route('/effects')
def effects():
    effects_list = [
        "Повышение глобальной температуры",
        "Таяние ледников и ледяных шапок",
        "Подъём уровня моря",
        "Более экстремальная погода (ураганы, наводнения, засухи)",
        "Исчезновение видов животных и растений"
    ]
    return render_template('effects.html', effects=effects_list)

@app.route('/stats')
def stats():
    # Данные для таблицы
    data = []
    for year in range(1970, 2024, 5):
        co2 = 325 + (year - 1970) * 1.5
        temp = -0.1 + (year - 1970) * 0.018
        data.append({
            'year': year,
            'co2': round(co2, 1),
            'temp': round(temp, 2)
        })
    return render_template('stats.html', data=data)

if __name__ == '__main__':
    app.run(debug=True)