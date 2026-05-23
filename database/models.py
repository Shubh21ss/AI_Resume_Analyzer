import sqlite3

DATABASE = 'resume_analyzer.db'


def create_connection():
    conn = sqlite3.connect(DATABASE)
    return conn


def create_tables():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS resumes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT,
        phone TEXT,
        ats_score REAL,
        uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')

    conn.commit()
    conn.close()


if __name__ == '__main__':
    create_tables()
    print('Tables created successfully.')