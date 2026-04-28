from flask import Flask, render_template, request
from db import get_connection

app = Flask(__name__)

# ---------------- HOME ----------------
@app.route('/')
def index():
    return render_template('index.html')


# ---------------- ADD CUSTOMER ----------------
@app.route('/add_customer', methods=['GET', 'POST'])
def add_customer():
    if request.method == 'POST':
        cid = request.form['customer_id']
        name = request.form['name']
        phone = request.form['phone']
        email = request.form['email']
        address = request.form['address']

        con = None
        try:
            con = get_connection()
            cur = con.cursor()

            cur.execute("""
                INSERT INTO Customer
                VALUES (:1, :2, :3, :4, :5)
            """, (cid, name, phone, email, address))

            con.commit()
            cur.close()

            return "Customer Added Successfully"

        except Exception as e:
            return f"Error: {str(e)}"
        finally:
            if con:
                con.close()

    return render_template('add_customer.html')


# ---------------- DELETE CUSTOMER ----------------
@app.route('/delete_customer', methods=['GET', 'POST'])
def delete_customer():
    if request.method == 'POST':
        cid = request.form['customer_id']

        con = None
        try:
            con = get_connection()
            cur = con.cursor()

            cur.execute("""
                DELETE FROM Customer
                WHERE customer_id = :1
            """, (cid,))

            if cur.rowcount == 0:
                msg = "Customer ID not found"
            else:
                msg = "Customer Deleted Successfully"

            con.commit()
            cur.close()

            return msg

        except Exception as e:
            return f"Error: {str(e)}"
        finally:
            if con:
                con.close()

    return render_template('delete_customer.html')


# ---------------- PLACE ORDER ----------------
@app.route('/place_order', methods=['GET', 'POST'])
def place_order():
    if request.method == 'POST':
        order_id = request.form['order_id']
        customer_id = request.form['customer_id']
        restaurant_id = request.form['restaurant_id']
        agent_id = request.form['agent_id']
        amount = request.form['amount']

        con = None
        try:
            con = get_connection()
            cur = con.cursor()

            cur.execute("""
                INSERT INTO Orders
                VALUES (:1, SYSDATE, :2, 'CONFIRMED', :3, :4, :5)
            """, (order_id, amount, customer_id, restaurant_id, agent_id))

            con.commit()
            cur.close()

            return "Order Placed Successfully"

        except Exception as e:
            return f"Error: {str(e)}"
        finally:
            if con:
                con.close()

    return render_template('place_order.html')


# ---------------- SHOW CUSTOMERS & ORDERS ----------------
@app.route('/show_customers')
def show_customers():
    con = None
    try:
        con = get_connection()
        cur = con.cursor()

        cur.execute("""
            SELECT c.customer_id, c.name, c.phone, c.email, c.address,
                   o.order_id, o.total_amount, o.order_status
            FROM Customer c
            LEFT JOIN Orders o
            ON c.customer_id = o.customer_id
            ORDER BY c.customer_id
        """)

        records = cur.fetchall()
        cur.close()

        return render_template('show_customer.html', records=records)

    except Exception as e:
        return f"Error: {str(e)}"
    finally:
        if con:
            con.close()


# ---------------- RUN APP ----------------
if __name__ == '__main__':
    app.run(debug=True)
