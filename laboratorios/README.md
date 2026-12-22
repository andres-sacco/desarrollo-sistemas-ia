# Laboratorios de Desarrollo de sistemas de IA

Código de los laboratorios, una carpeta por semana de la cursada (`semana01` a `semana12`). Las semanas 7, 13 y 14 (parcial 1, cierre y parcial 2) no tienen laboratorio. Es el mismo código de las diapositivas de cada semana, más algunos archivos de apoyo que no entran en ellas:

- `semana05/src/conecta.py`: reúne los datos y el preprocesador de la primera parte, para registrar los experimentos en MLflow.
- `semana06/entrenar.py`: entrena el modelo y lo guarda en `modelo.joblib`, que usa la API.
- `semana06/requirements.txt`: las dependencias de la imagen Docker y de las pruebas.

Las semanas 1, 5, 6 y 12 juntan dos temas, y su carpeta tiene el código de los dos. En la semana 6, `main.py` ya incluye el registro de cada pedido y `/metrics`, que se agregan en la segunda parte; el versionado con DVC está en `comandos.txt`.

## Preparar el entorno

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Los archivos `comandos.txt` tienen los comandos de terminal y las consultas de las diapositivas. En la semana 10, los tres scripts comparten variables y se corren en orden en el mismo notebook o sesión. En la semana 4, el asistente imprime el prompt si no se configuran `LLM_URL`, `LLM_MODEL` y `LLM_KEY`.

## Cómo se genera

No edites estos archivos a mano: se regeneran desde las diapositivas con `python ../generador/extraer_laboratorios.py`. Para probar que todo corre, usá `python ../generador/probar_laboratorios.py`.
