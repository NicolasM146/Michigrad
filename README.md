# Michigrad

Práctica 8 de Lógica e Inteligencia Artificial. El punto 1 implementa una red
con una capa oculta de dos neuronas ReLU y una salida lineal.

## Instalación y ejecución en Windows

Con Python 3.12 y Git disponibles, abrí PowerShell en la carpeta del proyecto.

Instalá NumPy con pip.

```powershell
py -m pip install -r .\requeriment.txt
```

Michigrad se usa desde su código fuente. El repositorio de la cátedra no tiene
la configuración de empaquetado que requiere pip. Clonalo una vez como carpeta
vecina del proyecto.

```powershell
git clone https://github.com/jwackito/michigrad.git ..\michigrad-src
```

En cada nueva sesión de PowerShell, configurá la ruta de importación y ejecutá
el script desde la carpeta del proyecto.

```powershell
$env:PYTHONPATH = (Resolve-Path ..\michigrad-src).Path
py .\Punto1.py
```

El script imprime una predicción inicial para la entrada `(0, 1)`.
