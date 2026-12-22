# Generador de las clases de Desarrollo de sistemas de IA

Las presentaciones se generan con `motor.py` a partir de `plantilla.pptx`, una copia de `M1_C2`. El motor conserva los fondos y layouts de la plantilla y dibuja cada diapositiva con las medidas, fuentes (Bebas Neue y Open Sans) y colores de las clases M1.

```bash
python motor.py          # todas las semanas
python motor.py 3 4      # solo las semanas 3 y 4 de la cursada
```

Requiere `python-pptx` y `Pillow`. Las presentaciones quedan en `../clases/`. El motor imprime un `AVISO` cuando un texto no entra en su caja, falta una ilustración o una diapositiva no tiene notas del orador.

## Semanas y módulos

El contenido está en módulos, `contenido/sNN.py`, con la numeración del diseño original de 18 semanas. `cursada.py` arma la presentación de cada una de las 14 semanas con clase de la cursada (16 semanas, del 08/03 al 25/06/2027):

- una semana con un solo módulo usa sus diapositivas y cambia el número del archivo (por ejemplo, el módulo `s03` es la presentación `DSIA_S02`);
- las semanas 1, 5, 6 y 12 juntan dos módulos: toman una selección de diapositivas de cada uno, por título, y agregan una portada, una agenda, un laboratorio integrado y un cierre propios. Si cambiás el título de una diapositiva que usa una semana combinada, actualizalo también en `cursada.py`, o el motor se detiene con un error que dice cuál falta;
- `MODULO_A_SEMANA` dice en qué semana se usa cada módulo. Lo usa `notebooks.py` para armar un notebook por semana: en las semanas combinadas, el notebook tiene una parte por módulo;
- `extraer_laboratorios.py` saca el código de las diapositivas de cada semana, ya armada por `cursada.py`, a `laboratorios/semanaNN/`. Los archivos de apoyo están en `apoyo/semanaNN/`.

Las presentaciones del diseño anterior (17 archivos `DSIA_S01` a `DSIA_S17`) se reemplazaron por estas 14.

## Contenido

Cada módulo es un archivo `contenido/sNN.py` con dos variables:

- `ARCHIVO`: nombre del `.pptx` en el diseño original, por ejemplo `DSIA_S03_Representacion_del_conocimiento`. `cursada.py` le cambia el número por el de la semana de la cursada.
- `DIAPOSITIVAS`: lista de diccionarios. Todos llevan `tipo` y `notas` (notas del orador, obligatorias). Los tipos con encabezado llevan `titulo` (hasta unos 30 caracteres; se muestra en mayúsculas) y `subtitulo` (una línea, hasta unos 90 caracteres).

## Tipos de diapositiva

| Tipo | Claves | Para qué |
| --- | --- | --- |
| `portada` | `titulo` | Primera diapositiva: banda azul con el título de la clase |
| `separador` | `titulo`, `detalle` opcional | Corte de sección, por ejemplo "Laboratorio" |
| `cierre` | `detalle` (tema de la clase siguiente) | Última diapositiva: "En la próxima clase" |
| `cajas` | `cajas`: 1 a 3 `{titulo, items: [..]}`; `imagen`; `lado`: `izq` o `der` (lado de las cajas); `nota` opcional | Conceptos con viñetas junto a una ilustración |
| `pasos` | `pasos`: 3 a 6 `{titulo, texto}`; `nota`; `imagen`; `alto` del cuerpo (por defecto 2.1 con imagen, 3.2 sin); `sin_numero` | Procesos y secuencias |
| `tabla` | `encabezados`, `filas` (hasta 7), `anchos` relativos opcional | Comparaciones; la primera columna va en azul |
| `letras` | `items`: 3 a 5 `{letra, titulo, texto}`; `imagen` | Lista con una letra o sigla grande por fila |
| `tarjetas` | `tarjetas`: 2 a 4 `{titulo, items}`; `nota`; `imagen`; `alto` | Tarjetas numeradas |
| `filas` | `filas`: hasta 6 pares `[etiqueta, texto]`; `ancho_etiqueta` | Definiciones, consignas, prompts |
| `codigo` | `codigo` (texto), `archivo` (rótulo), `explicacion` (viñetas, opcional), `titulo_explicacion` | Código del laboratorio |
| `grafico` | `tipo_grafico`: `linea`, `barras` o `dispersion`; `categorias`; `series` `{nombre: valores}` (en dispersión, listas de `(x, y)`); `eje_x`, `eje_y`, `y_min`, `y_max`, `x_min`, `x_max`, `formato`; `comentario` (viñetas) | Gráfico nativo con comentario |
| `diagrama` | `nodos`: `{id, texto, x, y, w, h, estilo}` en pulgadas; `flechas`: `[origen, destino, etiqueta opcional]`; `nota` | Arquitecturas y flujos |
| `metricas` | `items`: 2 a 4 `{valor, etiqueta}`; `nota`; `imagen` | Cifras grandes |
| `laboratorio` | `objetivo`, `pasos` (viñetas), `herramientas` (2 a 4 rótulos), `imagen` | Presentación del laboratorio |
| `pregunta` | `numero`, `pregunta`, `opciones` (4), `correcta` (índice 0 a 3), `imagen` | Pregunta de repaso; la correcta lleva la marca verde |

Estilos de nodo en `diagrama`: `azul` (por defecto), `negro`, `celeste`, `oscuro`, `nota` y `marco` (un recuadro blanco con borde azul que agrupa otros nodos; el texto va arriba). La zona útil va de x = 0.6 a 12.7 y de y = 1.6 a 7.2 pulgadas. Si hay `nota`, dejar libre desde y = 6.5.

## Ilustraciones

Están en `ilustraciones/` y se nombran sin extensión: `bloques`, `busqueda`, `calendario`, `caminos`, `cartel`, `cerebro`, `codigo`, `computadora`, `dudas`, `enchufe`, `engranajes`, `equipo_bandera`, `escritor`, `escritorio`, `estrategia`, `explorador`, `lapiz`, `lupa_datos`, `manos`, `pensando`, `pregunta`, `premio`, `quiz`, `red_personas`, `riesgo`, `rompecabezas`, `salto`, `seguridad`, `si_no`, `tableros`, `verdadero_falso`, `videollamada`.
