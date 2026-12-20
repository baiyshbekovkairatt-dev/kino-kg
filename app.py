from flask import Flask, request, redirect
app = Flask(__name__)

kinolar = [
    {"at":"Аватар 2","ball":8.5,"jyl":2022,"janr":"Фантастика","trailer":"d9MyW8Wc5kI","sur":"https://image.tmdb.org/t/p/w500/t6HIqrRAclMCA60NsSmeqe9RmNV.jpg"},
    {"at":"Бэтмен","ball":8.8,"jyl":2022,"janr":"Боевик","trailer":"mqqft2x_Aa4","sur":"https://image.tmdb.org/t/p/w500/74xTEgt7R36Fpooo50r9T25onhq.jpg"},
    {"at":"Гарри Поттер","ball":9.0,"jyl":2001,"janr":"Фэнтези","trailer":"VyHV0BRtdxo","sur":"https://image.tmdb.org/t/p/w500/wuMc08IPKEatf9rnMNXvIDxqP4W.jpg"},
    {"at":"Человек-Паук","ball":8.7,"jyl":2021,"janr":"Боевик","trailer":"JfVOs4VSpmA","sur":"https://image.tmdb.org/t/p/w500/1g0dhYtq4irTY1GPXvft6k4YLjm.jpg"},
    {"at":"Интерстеллар","ball":9.1,"jyl":2014,"janr":"Фантастика","trailer":"zSWdZVtXT7E","sur":"https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg"},
    {"at":"Джон Уик 4","ball":8.4,"jyl":2023,"janr":"Боевик","trailer":"qEVUtrk8_B4","sur":"https://image.tmdb.org/t/p/w500/vZloFAK7NmvMGKE7VkF5UHaz0I.jpg"},
    {"at":"Мстители: Финал","ball":8.9,"jyl":2019,"janr":"Боевик","trailer":"TcMBFSGVi1c","sur":"https://image.tmdb.org/t/p/w500/or06FN3Dka5tukK1e9sl16pB3iy.jpg"},
    {"at":"Джокер","ball":8.6,"jyl":2019,"janr":"Драма","trailer":"zAGVQLfh8D0","sur":"https://image.tmdb.org/t/p/w500/udDclJoHjfjb8Ekgsd4FDteOkCU.jpg"},
    {"at":"Дюна 2","ball":8.8,"jyl":2024,"janr":"Фантастика","trailer":"Way9Dexny3w","sur":"https://image.tmdb.org/t/p/w500/1pdfLvkbY9ohJlCjQH2CZjjYVvJ.jpg"},
    {"at":"Оппенгеймер","ball":8.9,"jyl":2023,"janr":"Драма","trailer":"uYPbbksJxIg","sur":"https://image.tmdb.org/t/p/w500/8Gxv8gSFCU0XGDykEGv7zR1n2ua.jpg"},
    {"at":"Барби","ball":7.5,"jyl":2023,"janr":"Комедия","trailer":"pBk4NYhWNMM","sur":"https://image.tmdb.org/t/p/w500/iuFNMS8U5cb6xfzi51Dbkovj7vM.jpg"},
    {"at":"Топ Ган 2","ball":8.6,"jyl":2022,"janr":"Боевик","trailer":"giXco2jaZ_4","sur":"https://image.tmdb.org/t/p/w500/62HCnUTziyWcpDaBO2i1DX17ljH.jpg"},
    {"at":"Стражи Галактики 3","ball":8.4,"jyl":2023,"janr":"Фантастика","trailer":"u3V5KDHRQvk","sur":"https://image.tmdb.org/t/p/w500/r2J02Z2OpNTctfOSN1Ydgii51I3.jpg"},
    {"at":"Аватар 1","ball":8.7,"jyl":2009,"janr":"Фантастика","trailer":"5PSNL1qE6VY","sur":"https://image.tmdb.org/t/p/w500/jRXYjXNq0Cs2TcJjLkki24MLp7u.jpg"},
    {"at":"Титаник","ball":9.0,"jyl":1997,"janr":"Драма","trailer":"kVrqfYjkTdQ","sur":"https://image.tmdb.org/t/p/w500/9xjZS2rlVxm8SFx8kPC3aIGCOYQ.jpg"},
    {"at":"Марио","ball":7.8,"jyl":2023,"janr":"Комедия","trailer":"TnGl01Fkudg","sur":"https://image.tmdb.org/t/p/w500/qNBAXBIQlnOThrVvA6mA2B5ggV6.jpg"},
    {"at":"Кунг-фу Панда 4","ball":8.0,"jyl":2024,"janr":"Комедия","trailer":"_inKs4eeHiE","sur":"https://image.tmdb.org/t/p/w500/kDp1vUBnMpe8ak4rjgl3cLELqjU.jpg"},
    {"at":"Форсаж 10","ball":7.2,"jyl":2023,"janr":"Боевик","trailer":"aOb15GVFZxU","sur":"https://dx35vtwkllhj9.cloudfront.net/universalstudios/fast-x/images/regions/us/onesheet.jpg"},
    {"at":"Головоломка 2","ball":8.5,"jyl":2024,"janr":"Комедия","trailer":"LEjhY15eCx0","sur":"https://thedisneydrivenlife.com/wp-content/uploads/2024/03/disney-pixar-inside-out-2-768x1138.jpeg"},
    {"at":"Шрек","ball":8.8,"jyl":2001,"janr":"Комедия","trailer":"CwXOrWvPBPk","sur":"https://image.tmdb.org/t/p/w500/w9ghdfKZtj69aFZMxlF03pWa97i.jpg"},
]
kommentariiler = {i: [] for i in range(len(kinolar))}
baalar = {i: [] for i in range(len(kinolar))}

@app.route('/')
def home():
    izdoo = request.args.get('q','').lower()
    janr = request.args.get('janr','Баары')
    kartochkalar = ""
    for i,k in enumerate(kinolar):
        if janr != 'Баары' and k['janr'] != janr: continue
        if izdoo and izdoo not in k['at'].lower(): continue
        ort = round(sum(baalar[i])/len(baalar[i]),1) if baalar[i] else k['ball']
        kartochkalar += f'''
        <a href="/kino/{i}" style="text-decoration:none;">
        <div style="background:#1a1a1a; border-radius:15px; padding:10px; width:200px; text-align:center;">
        <img src="{k['sur']}" onerror="this.onerror=null; this.src='{k.get('sur2', k['sur'])}'" width="180" ...
            <b style="color:white;">{k['at']}</b><br>
            <span style="color:gold;">⭐ {ort} | {k['janr']}</span><br><br>
            <button style="background:orange; border:none; padding:8px 20px; border-radius:20px; font-weight:bold; cursor:pointer;">Смотреть</button>
        </div></a>'''
    knopkalar = "".join([f'<a href="/?janr={j}"><button style="padding:8px 15px; border-radius:20px; margin:3px; background:{"orange" if janr==j else "#333"}; color:white; border:none; cursor:pointer;">{j}</button></a>' for j in ['Баары','Боевик','Фантастика','Комедия','Драма','Фэнтези']])
    return f'''
    <body style="background:#111; font-family:Arial; margin:0;">
        <h1 style="text-align:center; color:orange;">🎬 KINO.KG</h1>
        <form style="text-align:center;"><input name="q" placeholder="Кино изде..." value="{request.args.get('q','')}" style="padding:10px; width:300px; border-radius:20px; border:none;">
        <button style="padding:10px 20px; border-radius:20px; background:orange; border:none; font-weight:bold;">Издөө</button></form>
        <div style="text-align:center; margin:15px;">{knopkalar}</div>
        <div style="display:flex; gap:15px; justify-content:center; flex-wrap:wrap; padding:20px;">{kartochkalar}</div>
    </body>'''

@app.route('/kino/<int:id>')
def kino_bet(id):
    k = kinolar[id]
    ort = round(sum(baalar[id])/len(baalar[id]),1) if baalar[id] else k['ball']
    komm = "".join([f'<div style="background:#222; padding:10px; border-radius:10px; margin:5px; text-align:left;"><b>👤 {c[0]}</b>: {c[1]}</div>' for c in kommentariiler[id]])
    return f'''
    <body style="background:#111; color:white; font-family:Arial; text-align:center; padding:20px;">
        <a href="/" style="color:orange;">← Артка</a>
        <h1>{k['at']}</h1><p>⭐ {ort} | 📅 {k['jyl']} | 🎭 {k['janr']}</p>
        <iframe width="800" height="450" src="https://www.youtube.com/embed/{k['trailer']}" style="border-radius:15px; border:none; max-width:95%;" allowfullscreen></iframe>
        <h3>⭐ Баа бер:</h3>
        <form action="/baa/{id}" method="post">
            <select name="baa" style="padding:10px; border-radius:10px;"><option>10</option><option>9</option><option>8</option><option>7</option><option>6</option><option>5</option></select>
            <button style="padding:10px 20px; background:orange; border:none; border-radius:20px; font-weight:bold;">Баа берүү</button>
        </form>
        <h3>💬 Комментарий:</h3>
        <form action="/komm/{id}" method="post">
            <input name="at" placeholder="Атың" required style="padding:10px; border-radius:10px; border:none;">
            <input name="tekst" placeholder="Комментарий жаз..." required style="padding:10px; width:300px; border-radius:10px; border:none;">
            <button style="padding:10px 20px; background:orange; border:none; border-radius:20px; font-weight:bold;">Жөнөтүү</button>
        </form>
        <div style="max-width:600px; margin:20px auto;">{komm if komm else '<p style="color:#888;">Азырынча комментарий жок, биринчи бол!</p>'}</div>
    </body>'''

@app.route('/komm/<int:id>', methods=['POST'])
def komm_koshuu(id):
    kommentariiler[id].append((request.form['at'], request.form['tekst']))
    return redirect(f'/kino/{id}')

@app.route('/baa/<int:id>', methods=['POST'])
def baa_beruu(id):
    baalar[id].append(int(request.form['baa']))
    return redirect(f'/kino/{id}')

import os
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)