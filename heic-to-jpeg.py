import sys
import pillow_heif
from PIL import Image
from tkinter import Tk 
from pathlib import Path
from datetime import datetime
from tkinter import filedialog
from rich.progress import track


root = Tk()
root.withdraw()
pillow_heif.register_heif_opener()

select_folder = filedialog.askdirectory(title="Elegir carpeta")

if select_folder:
  print(f"Carpeta seleccionada")
  now = datetime.now()
else:
  print("Nada seleccionado, que tenga un buen dia")
  sys.exit()
  

ruta = Path(f"{select_folder}")
print(ruta)

salida = ruta / now.strftime(f"%d-%m-%Y")

salida.mkdir(parents=True, exist_ok=True)

total = 0
exito = 0
fallos = 0

for archivos in track(ruta.glob("*.heic", case_sensitive=False)):
  total += 1
  img = Image.open(archivos)
  try:
    img.save(salida / archivos.with_suffix(".JPEG").name , format="JPEG", exif=img.info.get("exif"))
    print(f"Imagen {archivos.name} - numero: {total} - Exito!")
    exito += 1
  except Exception as e:
    print(f"Fatal error: {e}")
    fallos += 1


print(f"Total de archivos encontrados:{total} \n \
      Casos de exito: {exito} \n \
      Casos de fallo: {fallos}")