from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)



def create_table():

    connection = sqlite3.connect('database.db')

    cursor = connection.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS mutation (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            gene_name TEXT NOT NULL,
            mutation_type TEXT NOT NULL
        )
    ''')

    connection.commit()
    connection.close()



@app.route('/')
def home():
    return render_template('index.html')



# Add Mutation Route


@app.route('/add-mutation', methods=['POST'])
def add_mutation():

    gene_name = request.form['gene_name']
    mutation_type = request.form['mutation_type']

    connection = sqlite3.connect('database.db')

    cursor = connection.cursor()

    cursor.execute(
        '''
        INSERT INTO mutation (gene_name, mutation_type)
        VALUES (?, ?)
        ''',
        (gene_name, mutation_type)
    )

    connection.commit()
    connection.close()

    return "Mutation Record Added Successfully"






if __name__ == '__main__':

    create_table()

    app.run(debug=True)