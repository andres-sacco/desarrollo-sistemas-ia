# Desarrollo de sistemas de IA: material de la cursada

Material armado a partir del temario, con el estilo de las clases `M1_Cxxx`.

- `Desarrollo de sistemas de IA temario detallado.md`: el temario, con el cronograma de 16 semanas, los laboratorios, las evaluaciones y la bibliografía.
- `Revision_material_DSIA.md`: la revisión del material contra los contenidos mínimos, con los cambios aplicados y el cambio de cronograma.

## Contenido

- `clases/`: 14 presentaciones, una por semana con clase (`DSIA_S01` a `DSIA_S14`), con notas del orador en todas las diapositivas. Siguen el cronograma de 16 semanas del temario (del 08/03 al 25/06/2027). Todas las clases usan el caso Conecta, un proveedor de internet ficticio que recibe reclamos de sus clientes. Las semanas 1, 5, 6 y 12 juntan dos temas en una clase. Las semanas 7 y 14 tienen un quiz de repaso para el día de cada parcial, y la 13 es el cierre de la cursada, con la defensa del TP. Las semanas 15 (sin clase fija) y 16 (recuperatorio) no tienen presentación.
- `evaluaciones/`: cada documento está en Markdown (`.md`) y en Word (`.docx`).
  - `Parcial_Tema_A`: fraude en reclamos de seguros.
  - `Parcial_Tema_B`: microcréditos.
  - `Recuperatorio_Tema_C`: ausencias a turnos médicos. Es el recuperatorio del parcial 1.
  - `Parciales_Clave_de_correccion`: soluciones y puntaje por ítem del parcial 1 y del recuperatorio tema C. Es solo para docentes.
  - `Parcial_2_Tema_D`: retención de clientes en una empresa de telefonía móvil.
  - `Parcial_2_Tema_E`: prevención del abandono en una universidad a distancia.
  - `Recuperatorio_Parcial_2_Tema_F`: auditoría de reintegros en una prepaga. Es el recuperatorio del parcial 2.
  - `Parcial_2_Clave_de_correccion`: soluciones y puntaje por ítem del parcial 2 y del recuperatorio tema F. Es solo para docentes.
  - `Cuestionario_1_Unidad_5`, `Cuestionario_2_Unidad_6`, `Cuestionario_3_Unidad_7`, `Cuestionario_Integrador_Unidades_5_a_7` y `Cuestionarios_Clave_de_correccion`: cuestionarios de práctica para el parcial 2, sin nota. Se publican después de las semanas 9, 11, 12 y 13; la clave dice cuándo publicar cada resolución.
  - `TP_Enunciado`: enunciado del trabajo práctico.
  - `TP_Rubrica`: rúbrica del trabajo práctico.
  - `Parcial_Practica_resuelto`: parcial de práctica con resolución comentada, para publicar con la clase de la semana 6, antes del parcial 1 (semana 7). Dice qué semanas repasar para cada ejercicio.
  - `Defensa_Preguntas_tipo`: guía de preguntas de la defensa oral, para publicar antes de la defensa (semana 13).
- `laboratorios/`: el código del laboratorio de cada semana (`semana01` a `semana12`), extraído de las diapositivas de esa semana, con archivos de apoyo y un `requirements.txt` con las versiones probadas. Se regenera con `generador/extraer_laboratorios.py` y se prueba con `generador/probar_laboratorios.py`.
- `notebooks/`: notebooks Jupyter por semana (`semana01` a `semana12`): una demo para el docente, la guía del laboratorio para el estudiante y la guía resuelta. Se generan con `generador/notebooks.py` desde `generador/cuadernos/`. Ver `notebooks/README.md`.
- `generador/`: el motor que arma las presentaciones y el contenido de cada clase. Su uso está explicado en `generador/README.md`.

## Regenerar

Necesitás Python con los paquetes `python-pptx`, `Pillow` y `python-docx`.

Para regenerar todas las presentaciones:

```bash
cd generador && python motor.py
```

Para regenerar los documentos Word desde los Markdown:

```bash
cd generador && python md_a_docx.py
```

## Semanas y módulos

El contenido de las clases está en módulos (`generador/contenido/sNN.py`), con la numeración del diseño original de 18 semanas. `generador/cursada.py` arma con ellos la presentación de cada semana:

| Semana | Presentación | Módulos de contenido |
| --- | --- | --- |
| 1 | `DSIA_S01_Sistemas_inteligentes_problema_y_metricas` | `s01` y `s02` |
| 2 a 4 | `DSIA_S02` a `DSIA_S04` | `s03` a `s05` |
| 5 | `DSIA_S05_Pipelines_seleccion_de_modelos_y_experimentos` | `s06` y `s07` |
| 6 | `DSIA_S06_Despliegue_MLOps_y_monitoreo` | `s08` y `s09` |
| 7 | `DSIA_S07_Repaso_integrador_y_parcial_1` | `s10` |
| 8 a 11 | `DSIA_S08` a `DSIA_S11` | `s11` a `s14` |
| 12 | `DSIA_S12_Deriva_AutoML_y_MAPE-K` | `s15` y `s16` |
| 13 | `DSIA_S13_Cierre_de_la_cursada` | `s17` |
| 14 | `DSIA_S14_Repaso_integrador_y_parcial_2` | `s18` |

Para cambiar una diapositiva, editá el módulo en `generador/contenido/sNN.py` y volvé a correr el motor con el número de la semana. Para cambiar qué diapositivas entran en una semana combinada, editá su función en `generador/cursada.py`. Si editás un `.pptx` a mano en PowerPoint, no lo regeneres después, porque se pierden esos cambios.
