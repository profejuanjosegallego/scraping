import requests
from bs4 import BeautifulSoup



url = "https://www.cesde.edu.co/"
html = requests.get(url).text
sopa = BeautifulSoup(html, "html.parser")
#print(sopa.title.get_text())

# 1 Título de la página
titulo = sopa.title.get_text()

#2 Enlaces de la pagina
enlaces = [etiqueta_a["href"] for etiqueta_a in sopa.select("a[href]")]
#print("Ejemplos enlaces:", enlaces[:10])

#3 Encabezados
h1 = [etiqueta_titulo.get_text for etiqueta_titulo in sopa.select("h1")]
h2 = [etiqueta_titulo.get_text(strip=True) for etiqueta_titulo in sopa.select("h2")]
h3 = [etiqueta_titulo.get_text(strip=True) for etiqueta_titulo in sopa.select("h3")]
#print("H1:", h1[:10])
#print("H2:", h2[:10])
#print("H3:", h3[:10])

#4 Párrafos 
parrafos = [parrafo.get_text(strip=True) for parrafo in sopa.select("p")]
#print("Párrafos:", parrafos[:5])

#5 Imágenes
imagenes = [{"src": (url, img.get("src",""))} for img in sopa.select("img[src]")]
print("Imágenes: ", imagenes[:5])
