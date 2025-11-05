import requests
from bs4 import BeautifulSoup

url = "https://www.cesde.edu.co/programas/"
html = requests.get(url).text
sopa = BeautifulSoup(html, "html.parser")

programas = []          # lista de dicts: {sede, programa_slug, programa_nombre, url}
por_sede = {}           # agrupado por sede: {sede: [dict, dict, ...]}

enlaces = [a["href"] for a in sopa.select("a[href]")]

for enlace in enlaces:
    partes = [p for p in enlace.split("/") if p]   # sin tocar el string original
    if "programas" in partes:
        i = partes.index("programas")              # posición donde empieza "programas"
        
        if len(partes) >= i + 3:                   # necesitamos: programas / sede / slug
            sede = partes[i + 1]
            print("sede",sede)
            programa_slug = partes[i + 2]
            print("programa",programa_slug)
            programa_nombre = programa_slug.replace("-", " ").title()


        '''  fila = {
                "sede": sede,
                "programa_slug": programa_slug,
                "programa_nombre": programa_nombre,
            }
            programas.append(fila)
            por_sede.setdefault(sede, []).append(fila)'''

print("Total programas:", len(programas))
print(programas[:5])  







        