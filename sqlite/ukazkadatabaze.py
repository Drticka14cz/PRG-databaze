import sqlite3

#Vytvoření spojení s databází

con = sqlite3.connect("game.db")

#vytvoření kurzoru pro pohyb v databázi
cur = con.cursor()

# user_input_character = input("Přidej charakter: ")
# user_input_class = input("Jaká bude classa: ")
# level = 1
# gold = 0


#zápis
# cur.execute("INSERT INTO characters (name, class, level, gold) VALUES (?,?,?,?)", (user_input_character, user_input_class, level, gold))

# #potvrzení akce
# con.commit()

cur.execute("SELECT * FROM characters")

#Získá data a uložíme je pod proměnnou
rows = cur.fetchall()
print(f"Rows jsou {rows}")

con.commit()
for i in rows:
    print(i)

con.close()