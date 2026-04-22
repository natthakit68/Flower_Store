import os
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db_connection():
    db_path = os.path.join(os.getcwd(), 'flowers_store.db')
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    flowers = conn.execute('SELECT f.*, c.name as category_name FROM Flowers f LEFT JOIN Categories c ON f.category_id = c.id').fetchall()
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    conn.close()
    return render_template('index.html', flowers=flowers, categories=categories, page='home')

@app.route('/categories')
def categories():
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    conn.close()
    return render_template('index.html', categories=categories, page='categories')

@app.route('/add_flower', methods=['GET', 'POST'])
def add_flower():
    if request.method == 'POST':
        name = request.form['name']
        category_id = request.form['category_id']
        price = request.form['price']
        description = request.form['description']
        conn = get_db_connection()
        conn.execute('INSERT INTO Flowers (name, category_id, price, description) VALUES (?, ?, ?, ?)',
                     (name, category_id, price, description))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    conn.close()
    return render_template('index.html', categories=categories, page='add_flower')

@app.route('/edit_flower/<int:id>', methods=['GET', 'POST'])
def edit_flower(id):
    conn = get_db_connection()
    flower = conn.execute('SELECT * FROM Flowers WHERE id = ?', (id,)).fetchone()
    if request.method == 'POST':
        name = request.form['name']
        category_id = request.form['category_id']
        price = request.form['price']
        description = request.form['description']
        conn.execute('UPDATE Flowers SET name = ?, category_id = ?, price = ?, description = ? WHERE id = ?',
                     (name, category_id, price, description, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    conn.close()
    return render_template('index.html', flower=flower, categories=categories, page='edit_flower')

@app.route('/delete_flower/<int:id>')
def delete_flower(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM Flowers WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/add_category', methods=['GET', 'POST'])
def add_category():
    if request.method == 'POST':
        name = request.form['name']
        conn = get_db_connection()
        conn.execute('INSERT INTO Categories (name) VALUES (?)', (name,))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('index.html', page='add_category')

@app.route('/edit_category/<int:id>', methods=['GET', 'POST'])
def edit_category(id):
    conn = get_db_connection()
    category = conn.execute('SELECT * FROM Categories WHERE id = ?', (id,)).fetchone()
    if request.method == 'POST':
        name = request.form['name']
        conn.execute('UPDATE Categories SET name = ? WHERE id = ?', (name, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    conn.close()
    return render_template('index.html', category=category, page='edit_category')

@app.route('/delete_category/<int:id>')
def delete_category(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM Categories WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
