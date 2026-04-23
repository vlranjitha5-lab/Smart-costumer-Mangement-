from flask import Flask, render_template, request, redirect
from models import session, Customer, Ticket, Device

app = Flask(__name__)

# HOME
@app.route("/")
def home():
    return render_template("index.html")


# ===================== CUSTOMERS =====================

@app.route("/customers")
def customers():
    data = session.query(Customer).all()
    return render_template("customers.html", customers=data)


@app.route("/add_customer", methods=["POST"])
def add_customer():
    c = Customer(
        name=request.form["name"],
        region=request.form["region"],
        plan=request.form["plan"]
    )
    session.add(c)
    session.commit()
    return redirect("/customers")


@app.route("/delete_customer/<int:id>")
def delete_customer(id):
    c = session.query(Customer).get(id)
    session.delete(c)
    session.commit()
    return redirect("/customers")


# ===================== TICKETS =====================

@app.route("/tickets")
def tickets():
    data = session.query(Ticket).all()
    return render_template("tickets.html", tickets=data)


@app.route("/add_ticket", methods=["POST"])
def add_ticket():
    t = Ticket(
        customer=request.form["customer"],
        issue=request.form["issue"],
        status=request.form["status"]
    )
    session.add(t)
    session.commit()
    return redirect("/tickets")


@app.route("/delete_ticket/<int:id>")
def delete_ticket(id):
    t = session.query(Ticket).get(id)
    session.delete(t)
    session.commit()
    return redirect("/tickets")


# ===================== DEVICES =====================

@app.route("/devices")
def devices():
    data = session.query(Device).all()
    return render_template("devices.html", devices=data)


@app.route("/add_device", methods=["POST"])
def add_device():
    d = Device(
        customer=request.form["customer"],
        device_name=request.form["device_name"],
        status=request.form["status"]
    )
    session.add(d)
    session.commit()
    return redirect("/devices")


@app.route("/delete_device/<int:id>")
def delete_device(id):
    d = session.query(Device).get(id)
    session.delete(d)
    session.commit()
    return redirect("/devices")


if __name__ == "__main__":
    app.run(debug=True)