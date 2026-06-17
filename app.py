from datetime import datetime
from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import func


# --------------------------------------------------
# FLASK CONFIGURATION
# --------------------------------------------------

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = \
    "postgresql://amazon_admin:aURvU7gtiVxu7hYZLZqECD0djb9Irl5o@dpg-d8nefq8k1i2s73d9aov0-a.oregon-postgres.render.com:5432/amazon_inspection_db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# --------------------------------------------------
# DATABASE MODELS
# --------------------------------------------------

class Audit(db.Model):
    __tablename__ = "audits"

    id = db.Column(db.Integer, primary_key=True)

    product = db.Column(db.String(50))
    mo = db.Column(db.String(50))
    dibujo = db.Column(db.String(50))
    revision = db.Column(db.String(20))
    inspector = db.Column(db.String(100))
    audit_date = db.Column(db.Date)
    serial_number = db.Column(db.String(50))
    overall_result = db.Column(db.String(10))


class AuditResult(db.Model):
    __tablename__ = "audit_results"

    id = db.Column(db.Integer, primary_key=True)

    audit_id = db.Column(
        db.Integer,
        db.ForeignKey("audits.id")
    )

    checkpoint = db.Column(db.String(255))
    result = db.Column(db.String(10))


# --------------------------------------------------
# DATABASE TEST
# --------------------------------------------------

@app.route("/dbtest")
def dbtest():
    try:
        db.session.execute(db.text("SELECT 1"))
        return "DATABASE CONNECTED!"
    except Exception as e:
        return str(e)


# --------------------------------------------------
# HOME
# --------------------------------------------------

@app.route("/")
def home():
    return render_template("home.html")



# --------------------------------------------------
# CAJON AMAZON
# --------------------------------------------------

@app.route("/cajon")
def cajon():
    return render_template("cajon.html")


@app.route("/save_cajon", methods=["POST"])
def save_cajon():

    mo = request.form["mo"]
    dibujo = request.form["dibujo"]
    revision = request.form["revision"]
    inspector = request.form["inspector"]
    
    fecha = datetime.strptime(
        request.form["fecha"],
        "%Y-%m-%d"
    ).date()
    
    serial_number = request.form["serial_number"]

    checkpoint_names = [
        "Soportes horizontales",
        "Dimension de union puerta y panel",
        "Tablitas internas",
        "Altura de paneles laterales",
        "Ancho de paneles laterales",
        "Tableta item 4",
        "Soportes horizontales",
        "GAP en tabletas laterales",
        "Componentes de foam completos",
        "Corte de foam de acuerdo spec",
        "Foams en posicion conforme plano",
        "Dimensiones criticas",
        "Forma pegado en las areas indicadas",
        "Componentes 12, 14 y 24 en posicion",
        "Posicion de contra broches",
        "Cantidad correcta de contrabroches",
        "Impresion correcta y legible",
        "Impresion en la posicion correcta",
        "Sello HT",
        "Etiqueta de codigo de barras colocada y en posicion correcta"
    ]

    checkpoints = []

    for i in range(1, 21):
        checkpoints.append(
            request.form.get(f"cp{i}")
        )

    overall_result = "GOOD"

    if "NOK" in checkpoints:
        overall_result = "BAD"

    audit = Audit(
        product="CAJON AMAZON",
        mo=mo,
        dibujo=dibujo,
        revision=revision,
        inspector=inspector,
        audit_date=fecha,
        serial_number=serial_number,
        overall_result=overall_result
    )

    db.session.add(audit)
    db.session.commit()

    for i in range(20):

        result = AuditResult(
            audit_id=audit.id,
            checkpoint=checkpoint_names[i],
            result=checkpoints[i]
        )

        db.session.add(result)

    db.session.commit()

    return f'''
    <h1>AUDIT SAVED SUCCESSFULLY</h1>

    <p><b>Audit ID:</b> {audit.id}</p>
    <p><b>Product:</b> CAJON AMAZON</p>
    <p><b>MO:</b> {mo}</p>
    <p><b>Inspector:</b> {inspector}</p>
    <p><b>Overall Result:</b> {overall_result}</p>

    <br>

    <a href="/cajon">
        <button>NEW CAJON AUDIT</button>
    </a>

    <br><br>

    <a href="/">
        <button>HOME</button>
    </a>
    '''






# --------------------------------------------------
# PALLET AMAZON
# --------------------------------------------------

@app.route("/pallet")
def pallet():
    return render_template("pallet.html")

@app.route("/save_pallet", methods=["POST"]) 
def save_pallet():

    mo = request.form["mo"]
    dibujo = request.form["dibujo"]
    revision = request.form["revision"]
    inspector = request.form["inspector"]
    
    fecha = datetime.strptime(
        request.form["fecha"],
        "%Y-%m-%d"
    ).date()
    
    serial_number = request.form["serial_number"]

    checkpoint_names = [
        "Dimensiones criticas",
        "T nuts bien ensamblados - funcionan?",
        "Altura del pallet en los tres puntos ok?",
        "Componente 4 en la posicion correcta?",
        "Tableta guia cajon en la posicion correcta",
        "Dimension de contra broches",
        "Tornilleria en contra broches",
        "Sello HT",
        "Posicion de barrotes guias",
        "Desbaste en barrotes guias",
        "Fieltros en barrotes guias",
        "Aplicacion de fieltros",
        "Dimensiones criticas en posicion de metal",
        "Presencia de metales",
        "Tornilleria en metales",
        "Tipo de tornillos en metales",
        "Posicion del metal del pallet #2",
        "GAP entre roll profile y triplay",
        "Bracket rear y front, con la forma correcta y felpa cubriendo el 90%",
        "Impresion completa y legible",
        "Etiqueta de codigo de barras colocada y en posicion correcta"
    ]

    checkpoints = []

    for i in range(1, 22):
        checkpoints.append(
            request.form.get(f"cp{i}")
        )

    overall_result = "GOOD"

    if "NOK" in checkpoints:
        overall_result = "BAD"

    audit = Audit(
        product="PALLET AMAZON",
        mo=mo,
        dibujo=dibujo,
        revision=revision,
        inspector=inspector,
        audit_date=fecha,
        serial_number=serial_number,
        overall_result=overall_result
    )

    db.session.add(audit)
    db.session.commit()

    for i in range(21):

        result = AuditResult(
            audit_id=audit.id,
            checkpoint=checkpoint_names[i],
            result=checkpoints[i]
        )

        db.session.add(result)

    db.session.commit()

    return f'''
    <h1>PALLET AUDIT SAVED SUCCESSFULLY</h1>

    <p><b>Audit ID:</b> {audit.id}</p>
    <p><b>Product:</b> PALLET AMAZON</p>
    <p><b>Overall Result:</b> {overall_result}</p>

    <br>

    <a href="/pallet">
        <button>NEW PALLET AUDIT</button>
    </a>

    <br><br>

    <a href="/">
        <button>HOME</button>
    </a>
    '''





# --------------------------------------------------
# RAMPA AMAZON
# --------------------------------------------------

@app.route("/rampa")
def rampa():
    return render_template("rampa.html")


@app.route("/save_rampa", methods=["POST"])
def save_rampa():

    mo = request.form["mo"]
    dibujo = request.form["dibujo"]
    revision = request.form["revision"]
    inspector = request.form["inspector"]

    fecha = datetime.strptime(
        request.form["fecha"],
        "%Y-%m-%d"
    ).date()

    serial_number = request.form["serial_number"]

    checkpoint_names = [
        "Altura total de rampa en los dos lados",
        "Grosor en inicio de rampa",
        "Altura de barrotes vs travesaños",
        "Alineacion de travesaños",
        "Barrotes reforzados",
        "Dimensiones de contra broches",
        "Tornilleria en contra broches",
        "Sello HT",
        "Posicion de barrotes guia",
        "Desbaste en barrotes guias",
        "Fieltros en barrotes guias",
        "Aplicación de fieltros",
        "Dimensiones criticas en metales",
        "Presencia de metales",
        "Tornilleria en metales",
        "Tipo de tornillos en metales",
        "Alineacion metales-inicio de rampa",
        "Metal de la rampa #11 al borde del metal #8",
        "Impresión completa y legible",
        "Etiqueta de codigo de barras colocado y en la posicion correcta"
    ]

    checkpoints = []

    for i in range(1, 21):
        checkpoints.append(
            request.form.get(f"cp{i}")
        )

    overall_result = "GOOD"

    if "NOK" in checkpoints:
        overall_result = "BAD"

    audit = Audit(
        product="RAMPA AMAZON",
        mo=mo,
        dibujo=dibujo,
        revision=revision,
        inspector=inspector,
        audit_date=fecha,
        serial_number=serial_number,
        overall_result=overall_result
    )

    db.session.add(audit)
    db.session.commit()

    for i in range(20):

        result = AuditResult(
            audit_id=audit.id,
            checkpoint=checkpoint_names[i],
            result=checkpoints[i]
        )

        db.session.add(result)

    db.session.commit()

    return f'''
    <h1>RAMPA AUDIT SAVED SUCCESSFULLY</h1>

    <p><b>Audit ID:</b> {audit.id}</p>

    <p><b>Product:</b> RAMPA AMAZON</p>

    <p><b>MO:</b> {mo}</p>

    <p><b>Inspector:</b> {inspector}</p>

    <p><b>Overall Result:</b> {overall_result}</p>

    <br>

    <a href="/rampa">
        <button>NEW RAMPA AUDIT</button>
    </a>

    <br><br>

    <a href="/">
        <button>HOME</button>
    </a>
    '''




# --------------------------------------------------
# CHARTS
# --------------------------------------------------

@app.route("/charts")
def charts():


    from_date = request.args.get("from_date")
    to_date = request.args.get("to_date")

# FIRST TIME USER OPENS CHARTS
# SHOW ONLY DATE FILTERS

    if not from_date or not to_date:

        return render_template(
            "charts.html",
            show_dashboard=False,
            from_date="",
            to_date=""
        )

# -----------------------------------
# APPLY DATE FILTER
# -----------------------------------

    audit_query = Audit.query

    from_date_obj = datetime.strptime(
    from_date,
    "%Y-%m-%d"
    ).date()

    to_date_obj = datetime.strptime(
    to_date,
    "%Y-%m-%d"
    ).date()

    audit_query = audit_query.filter(
    Audit.audit_date >= from_date_obj
    )

    audit_query = audit_query.filter(
    Audit.audit_date <= to_date_obj
    )

# -----------------------------------
# KPI CALCULATIONS
# -----------------------------------

    total_audits = audit_query.count()

    total_good = audit_query.filter(
        Audit.overall_result == "GOOD"
    ).count()

    total_bad = audit_query.filter(
        Audit.overall_result == "BAD"
    ).count()

    overall_yield = 0

    if total_audits > 0:
        overall_yield = round(
            total_good / total_audits * 100,
            2
        )



    # -----------------------------------
    # PRODUCT SUMMARY
    # -----------------------------------

    products = []

    for product in [
        "CAJON AMAZON",
        "PALLET AMAZON",
        "RAMPA AMAZON"
    ]:

        product_query = audit_query.filter(
            Audit.product == product
        )

        total = product_query.count()

        good = product_query.filter(
            Audit.overall_result == "GOOD"
        ).count()

        bad = product_query.filter(
            Audit.overall_result == "BAD"
        ).count()

        yield_pct = 0

        if total > 0:
            yield_pct = round(
                good / total * 100,
                2
            )

        products.append({
            "product": product,
            "total": total,
            "good": good,
            "bad": bad,
            "yield": yield_pct
        })

# -----------------------------------
# PARETO OF WORST CHECKPOINTS
# -----------------------------------

    pareto = db.session.query(
        AuditResult.checkpoint,
        func.count(AuditResult.id).label("qty")
    ).join(
        Audit,
        Audit.id == AuditResult.audit_id
    ).filter(
        AuditResult.result == "NOK",
        Audit.audit_date >= from_date_obj,
        Audit.audit_date <= to_date_obj
    ).group_by(
        AuditResult.checkpoint
    ).order_by(
        func.count(AuditResult.id).desc()
    ).limit(10).all()







    # -----------------------------------
    # SHOW DASHBOARD
    # -----------------------------------

    return render_template(
        "charts.html",
        show_dashboard=True,
        total_audits=total_audits,
        total_good=total_good,
        total_bad=total_bad,
        overall_yield=overall_yield,
        products=products,
        pareto=pareto,
        from_date=from_date,
        to_date=to_date
    )



# --------------------------------------------------
# START APPLICATION
# --------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True)