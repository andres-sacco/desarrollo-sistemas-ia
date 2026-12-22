# Notebooks de clase

Cada semana con laboratorio tiene tres notebooks, con el número de la semana de la cursada (`semana01` a `semana12`). Las semanas 7, 13 y 14 (parcial 1, cierre y parcial 2) no tienen notebook.

| Carpeta | Para quién | Qué tiene |
|---|---|---|
| `demos/` | Docente | Demostración de 5 a 15 minutos para correr en vivo durante la teoría. Ya trae las salidas guardadas, por si no hay tiempo de ejecutar. |
| `guias/` | Estudiantes | Guía del laboratorio con ejercicios para completar (`...`). Cada ejercicio tiene una celda de comprobación: si corre sin error, el ejercicio está bien. |
| `guias_resueltas/` | Docente | La misma guía con las soluciones y las salidas. No compartir con el curso antes de la clase. |

Las semanas 1, 5, 6 y 12 juntan dos temas, así que sus notebooks tienen dos partes. Los ejercicios se numeran dentro de cada parte. En esas semanas la teoría tiene la mitad del tiempo: en la demo, elegí las secciones que mejor acompañan las diapositivas. En la guía de la semana 6, la sección "En casa" (registros, DVC y reentrenamiento) queda para terminar fuera de clase.

## Cómo usarlos

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r ../laboratorios/requirements.txt
jupyter lab
```

Todos los datos son sintéticos y se generan dentro del notebook con semilla fija. No hace falta red ni claves de API.

## Cómo modificarlos

No editar los `.ipynb` a mano: se generan desde `generador/cuadernos/sNN.py`, que conservan el número de módulo del diseño original. La tabla de semanas y módulos está en el `README.md` principal.

```bash
cd ../generador
python notebooks.py                # regenera todas las semanas
python notebooks.py 5 --ejecutar   # regenera la semana 5 y ejecuta demo y guía resuelta
```

Con `--ejecutar` el generador corre la demo y la guía resuelta en un directorio temporal, guarda las salidas y avisa si alguna celda falla.
