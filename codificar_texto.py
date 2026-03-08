from PIL import Image
import os

def string_to_binary(x):
    aux = []
    for char in x:
        number = ord(char)
        binary = format(number,'08b')
        aux.append(binary)
    return "".join(aux)

def modificar_color(color, bit):
    return (color & 254) | int(bit)
def read_img(ruta):
    img = Image.open(ruta)
    img = img.convert('RGB')
    pixeles = img.load()
    ancho, alto = img.size
    return pixeles , ancho, alto, img


def hide_text_img(texto, ruta_original, ruta_salida):
    
    pixeles, ancho, alto, img = read_img(ruta_original)

    texto = texto + "###"
    texto_binario = string_to_binary(texto)
    cont_bit = 0
    total_bits = len(texto_binario)
    
    for y in range(alto):
        for x in range(ancho):
            if cont_bit < total_bits:
                r, g, b = pixeles[x, y]
                if cont_bit < total_bits:
                    r = modificar_color(r, texto_binario[cont_bit])
                    cont_bit += 1
                if cont_bit < total_bits:
                    g = modificar_color(g, texto_binario[cont_bit])
                    cont_bit += 1
                if cont_bit < total_bits:
                    b = modificar_color(b, texto_binario[cont_bit])
                    cont_bit += 1
                pixeles[x, y] = (r, g, b)
            else:
                break 
        if cont_bit >= total_bits:
            break 
    img.save(ruta_salida)
    print(f"¡Éxito! Mensaje oculto guardado en {ruta_salida}")


if __name__ == "__main__":
    import os

    while True:
        ruta_img = input("Introduce la ruta de la imagen original: ")
        if os.path.isfile(ruta_img):
            break
        print("❌ Error: No se encuentra el archivo. Asegúrate de incluir la extensión (ej. imagen.png).")

    ruta_salida = input("Introduce el nombre para la salida de la imagen (ej. resultado.png): ")
    mensaje = input("Introduce el mensaje: ")
    
    try:
        hide_text_img(mensaje, ruta_img, ruta_salida)
    except Exception as e:
        print(f"Ocurrió un error inesperado al procesar la imagen: {e}")