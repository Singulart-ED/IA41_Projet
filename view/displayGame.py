import tkinter as tk

root = tk.Tk()
root.title("Plateau de Teeko")

# getting screen's height in pixels
height = int(root.winfo_screenheight())

# getting screen's width in pixels
width = int(root.winfo_screenwidth())

size = (str(width) + "x" + str(height))

root.geometry(size)

# Dimensions du plateau
TAILLE_CASE = int(width / 12)
MARGE = 50
TAILLE_CANVAS = MARGE * 2 + TAILLE_CASE * 4

C = tk.Canvas(root, bg="#F3E5AB", height=TAILLE_CANVAS, width=TAILLE_CANVAS)
C.pack()

def clic_case(i, j):
    print(f"Case cliquée : ligne {i}, colonne {j}")

# 1. Dessiner les lignes (horizontales, verticales et diagonales)
for i in range(5):
    coord = MARGE + i * TAILLE_CASE
    # Lignes horizontales et verticales
    C.create_line(MARGE, coord, MARGE + 4 * TAILLE_CASE, coord, width=2, fill="#5C4033")
    C.create_line(coord, MARGE, coord, MARGE + 4 * TAILLE_CASE, width=2, fill="#5C4033")

# Diagonales principales et secondaires
for i in range(4):
    for j in range(4):
        x1 = MARGE + j * TAILLE_CASE
        y1 = MARGE + i * TAILLE_CASE
        x2 = x1 + TAILLE_CASE
        y2 = y1 + TAILLE_CASE
        C.create_line(x1, y1, x2, y2, width=1, fill="#8B7355")
        C.create_line(x1, y2, x2, y1, width=1, fill="#8B7355")

# 2. Dessiner les 25 emplacements (cercles cliquables)
cases = []
RAYON = 20

for i in range(5):
    row = []
    for j in range(5):
        cx = MARGE + j * TAILLE_CASE
        cy = MARGE + i * TAILLE_CASE
        
        oval = C.create_oval(
            cx - RAYON, cy - RAYON, 
            cx + RAYON, cy + RAYON, 
            fill="white", outline="#5C4033", width=2
        )
        # Rendre chaque cercle cliquable
        C.tag_bind(oval, "<Button-1>", lambda event, r=i, c=j: clic_case(r, c))
        row.append(oval)
    cases.append(row)

root.mainloop()
