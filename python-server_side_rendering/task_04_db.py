#!/usr/bin/python3
"""Flask application displaying product data from JSON, CSV, or SQLite."""

import csv
import json
import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)


def read_json(filepath):
    """Read and parse product data from a JSON file."""
    with open(filepath, 'r', encoding='utf-8') as file:
        return json.load(file)


def read_csv(filepath):
    """Read and parse product data from a CSV file."""
    products = []
    with open(filepath, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            products.append({
                'id': int(row['id']),
                'name': row['name'],
                'category': row['category'],
                'price': float(row['price'])
            })
    return products


def read_sql(db_path='products.db'):
    """Read and parse product data from a SQLite database."""
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, category, price FROM Products')
        rows = cursor.fetchall()
        return [
            {
                'id': row[0],
                'name': row[1],
                'category': row[2],
                'price': row[3]
            }
            for row in rows
        ]
    finally:
        conn.close()


@app.route('/')
def home():
    """Render the home page."""
    return render_template('index.html')


@app.route('/about')
def about():
    """Render the about page."""
    return render_template('about.html')


@app.route('/contact')
def contact():
    """Render the contact page."""
    return render_template('contact.html')


@app.route('/items')
def items():
    """Render the items page from items.json."""
    try:
        with open('items.json', 'r', encoding='utf-8') as file:
            data = json.load(file)
            items_list = data.get('items', [])
    except (FileNotFoundError, json.JSONDecodeError):
        items_list = []
    return render_template('items.html', items=items_list)


@app.route('/products')
def products():
    """Render product data from JSON, CSV, or SQLite based on parameters."""
    source = request.args.get('source')
    product_id = request.args.get('id')

    if source == 'json':
        data = read_json('products.json')
    elif source == 'csv':
        data = read_csv('products.csv')
    elif source == 'sql':
        try:
            data = read_sql('products.db')
        except sqlite3.Error as err:
            return render_template(
                'product_display.html',
                error=f'Database error: {err}'
            )
    else:
        return render_template('product_display.html', error='Wrong source')

    if product_id is not None:
        try:
            target_id = int(product_id)
            data = [
                product for product in data
                if int(product.get('id')) == target_id
            ]
        except (ValueError, TypeError):
            data = []

        if not data:
            return render_template(
                'product_display.html',
                error='Product not found'
            )

    return render_template('product_display.html', products=data)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
