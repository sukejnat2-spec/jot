import sqlite3

c = sqlite3.connect('notetakingManager.db')
for row in c.execute('SELECT * FROM accounts'):
    print(row)

c.close()