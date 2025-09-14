import os
import shutil

CATEGORIAS = {
    "imagenes" : [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "documentos" : [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "videos" : [".mp4", ".avi", ".mov", ".mkv"],
    "musica" : [".mp3", ".wav", ".aac"],
    "comprimidos" : [".zip", ".rar", ".tar", ".gz"],
    "scripts" : [".py", ".js", ".java", ".cpp", ".c"],
    "otros" : [""]
}

def organizar_carpeta(ruta):
    if not os.path.isdir(ruta):
        print("La ruta no existe o no es una carpeta")
        return
    for archivo in os.listdir(ruta):
        ruta_archivo = os.path.join(ruta, archivo)

        if os.path.isdir(ruta_archivo):
            continue
        
        extension = os.path.splitext(archivo)[1].lower()
        movido = False

        for categoria, extensiones in CATEGORIAS.items():
            if extension in extensiones:
                carpeta_destino = os.path.join(ruta, categoria)
                os.makedirs(carpeta_destino, exist_ok=True)
                shutil.move(ruta_archivo, os.path.join(carpeta_destino, archivo))
                movido = True
                break

        if not movido:
            carpeta_destino = os.path.join(ruta, "otros")
            os.makedirs(carpeta_destino, exist_ok=True)
            shutil.move(ruta_archivo, os.path.join(carpeta_destino, archivo))
    print("Archivos organizados correctamente")


def main():
    print("Organizador de archivos")
    ruta = input("Ingrese la ruta de la carpeta a organizar: ").strip()
    organizar_carpeta(ruta)

if __name__ == "__main__":
    main()