# Curve-fitting
Ajuste de curvas dosis–respuesta (modelo 4PL) para datos de viabilidad celular de MCF7 tratada con bortezomib. Filtrado automático, estimación de IC₅₀, pendiente de Hill, límites superior/inferior y generación de curvas suavizadas en escala logarítmica.

# Ajuste de Curvas Dosis–Respuesta en Ensayos de Viabilidad Celular

Este repositorio contiene un script en Python para ajustar una curva dosis–respuesta con un modelo logístico de cuatro parámetros (4PL), ampliamente utilizado en farmacología para estimar parámetros como **IC₅₀**, **pendiente (n)** y límites superior e inferior de respuesta biológica (**Smax**, **Smin**).

El análisis se basa en datos de viabilidad celular obtenidos para la línea MCF7 tratada con **bortezomib** durante 24 horas, bajo condiciones experimentales controladas.


##  ¿Qué hace este script?

✔ Filtra automáticamente los datos experimentales según:  
- cell_line = MCF7  
- agent = bortezomib  
- treatment_time = 24h  
- seeding_density = 7500  
- resazurin_concentration = 10%  
- antibiotics = no  

✔ Agrupa por dosis y calcula el promedio de la viabilidad.

✔ Ajusta un modelo logístico 4PL mediante `scipy.optimize.curve_fit`.

✔ Genera una curva suavizada con 1000 puntos.

✔ Grafica:
- Datos experimentales (scatter)  
- Curva ajustada  
- Parámetros estimados incrustados en la imágen  

✔ Exporta la figura en alta resolución (`curve_fitting3.png`).



##  Modelo utilizado (4PL)

La ecuación ajustada es:

\[
S(x) = S_{min} + \frac{S_{max} - S_{min}}{1 + (x/IC_{50})^n}
\]

Donde:

- **Smax** = respuesta máxima  
- **Smin** = respuesta mínima  
- **IC50** = concentración que reduce la respuesta al 50%  
- **n** = pendiente / coeficiente de Hill  



---

##  Instalación 
Dependencias principales:

* numpy
* pandas
* scipy
* matplotlib
* seaborn

### 3. Ejecutar el análisis

```bash
python curve_fitting.py
```

Esto generará:

* Tabla de parámetros ajustados en consola
* Figura `curve_fitting3.png`

---

## 📊 Interpretación de la gráfica

La gráfica incluye:

* Eje X en escala logarítmica (dosis nM)
* Eje Y: supervivencia (%)
* Nube de puntos experimentales
* Curva sigmoidal ajustada
* Parámetros estimados dentro de un recuadro blanco

Valores importantes:

* **IC₅₀** → sensibilidad al tratamiento
* **n (Hill)** → cooperatividad / pendiente
* **Smax / Smin** → límites superior e inferior del modelo

---

##  Formato del archivo de entrada

`ANOVA_input.txt` debe ser un archivo `.txt` separado por tabulaciones que incluya:

* cell_viability
* cell_line
* agent
* dose
* treatment_time
* seeding_density
* resazurin_concentration
* antibiotics
  *(Y otras columnas adicionales aunque no se usen para este ajuste)*

---

##  Licencia

Este proyecto está disponible bajo licencia **MIT**.

---

