from PIL import Image

def read_img(ruta):
    img = Image.open(ruta)
    img = img.convert('RGB')
    pixeles = img.load()
    ancho, alto = img.size
    return pixeles , ancho, alto, img

def decoder(color):
    if color % 2 == 0:
        return "0"
    else: 
        return "1"
    
def extraer_mensaje_oculto(ruta):
    pixeles, ancho, alto, img = read_img(ruta)

    bits_acumulados = ""
    mensaje_descubierto = ""

    for y in range(alto):
        for x in range(ancho):
            r, g ,b = pixeles[x,y]
            colores = [r,g,b]
            for color in colores:
                bits_acumulados += decoder(color)
                if len(bits_acumulados) == 8:
                    letra = chr(int(bits_acumulados,2))
                    mensaje_descubierto += letra

                    bits_acumulados = ""

                    if mensaje_descubierto.endswith("###"):
                        return mensaje_descubierto[:-3]
    return "Mensaje no encontrado"

if __name__ == "__main__":
    ruta_img = input("Introduce la ruta de la imagen: ")
    print(extraer_mensaje_oculto(ruta_img))
