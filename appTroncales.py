import sys
import os
import pandas as pd 
import matplotlib.pyplot as plt
from PySide6.QtWidgets import QApplication, QHeaderView, QMainWindow, QTableWidgetItem, QVBoxLayout
from PySide6.QtGui import QColor
from PySide6.QtCore import Qt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from interfaz_ui import Ui_MainWindow
os.environ["QT_API"] = "pyside6"

#Lee el archivo y convierte los datos#
archivo_csv = "troncales.csv"
datos = pd.read_csv(archivo_csv, sep=",")
datos["troncal"] = datos["troncal"].astype(str).str.strip()
datos["timestamp"] = pd.to_datetime(datos["timestamp"], errors="coerce")
for columna in ["latencia", "jitter", "perdida", "llamadas"]:
    datos[columna] = pd.to_numeric(datos[columna], errors="coerce")
    
    
                    ######Diseno de Graficos######
#Grafico de LATENCIA Y JITTER"
dias= {0:"Lun", 1:"Mar", 2:"Mié", 3:"Jue", 4:"Vie", 5:"Sáb", 6:"Dom"}
def graficolatencia_jitter(troncal_elegido, tiempo, latencia, jitter, ax= None):
    umbrallatencia= 150
    umbraljitter= 30
    if ax is None:
        _, ax= plt.subplots(figsize=(8,2))
    else:
        ax.clear()
    
    m_lat = latencia.notna()
    m_jit = jitter.notna()

    ax.plot(tiempo[m_lat], latencia[m_lat] + 50, label="Latencia", color= "tab:blue", linewidth= 1.0)
    ax.plot(tiempo[m_jit], jitter[m_jit], label= "Jitter", color= "tab:green", linewidth= 1.0)
    ax.axhline(umbrallatencia, color= "red", linestyle= "--", linewidth= 1.0, label= "Umbral latencia")
    ax.axhline(umbraljitter, color= "orange", linestyle= "--", linewidth= 1.0, label= "Umbral jitter")

    start= tiempo.min().normalize()
    end= tiempo.max().normalize() + pd.Timedelta(days= 1)

    fechasticks= pd.date_range(start, end, freq= "D")
    etiquetas= [dias.get(fecha.weekday(), "") for fecha in fechasticks]
    ax.set_xticks(fechasticks)
    ax.set_xticklabels(etiquetas) 
    ax.set_xlim(start, end)


    ax.set_title(f"Latencia y jitter de la troncal {troncal_elegido} (ms)")
    ax.set_ylabel("Tiempo (ms)")
    ax.set_yticks([0, 50, 100, 150, 200])
    ax.set_ylim(bottom=0)
    ax.grid(True, linestyle="-", color= "gray", alpha= 0.7)
    ax.legend(loc= "upper center", bbox_to_anchor= (0.5, -0.22), ncol=4, fontsize= 8)
    return ax.figure, ax

#Grafico de PERDIDA
def grafico_perdida(tiempo, perdida, ax= None):
    umbralperdida= 1
    if ax is None:
        _, ax= plt.subplots(figsize=(8,2))
    else:
        ax.clear()
        
    m_per = perdida.notna()

    ax.plot(tiempo[m_per], perdida[m_per], label= "perdida", color= "tab:blue", linewidth= 1.0)
    ax.axhline(umbralperdida, color= "purple", linestyle= "--", linewidth= 1.0, label= "Umbral perdida")
   
    start= tiempo.min().normalize()
    end= tiempo.max().normalize() + pd.Timedelta(days= 1)

    fechasticks= pd.date_range(start, end, freq= "D")
    etiquetas= [dias.get(fecha.weekday(), "") for fecha in fechasticks]
    ax.set_xticks(fechasticks)
    ax.set_xticklabels(etiquetas) 
    ax.set_xlim(start, end)


    ax.set_title(f"Perdida de paquetes (%)")
    ax.set_ylabel("Perdida (%)")
    ax.set_yticks([0, 2, 4])
    ax.set_ylim(bottom=0)
    ax.grid(True, linestyle="-", color= "gray", alpha= 0.7)
    ax.legend(loc= "upper center", bbox_to_anchor= (0.5, -0.22), ncol= 2, fontsize= 8)
    return ax.figure, ax


#Grafico de CANTIDAD DE LLAMADAS
def grafico_llamadas(tiempo, llamadas, ax= None):
    if ax is None:
        _, ax= plt.subplots(figsize=(8,2))
    else:
        ax.clear()
        
    m_llamadas = llamadas.notna()

    ax.plot(tiempo[m_llamadas], llamadas[m_llamadas], label= "llamadas", color= "skyblue", linewidth= 1.0)
   
    start= tiempo.min().normalize()
    end= tiempo.max().normalize() + pd.Timedelta(days= 1)

    fechasticks= pd.date_range(start, end, freq= "D")
    etiquetas= [dias.get(fecha.weekday(), "") for fecha in fechasticks]
    ax.set_xticks(fechasticks)
    ax.set_xticklabels(etiquetas) 
    ax.set_xlim(start, end)


    ax.set_title(f"Llamadas activas")
    ax.set_ylabel("Llamadas")
    ax.set_yticks([0, 6, 12])
    ax.set_ylim(0,12)
    ax.grid(True, linestyle="-", color= "gray", alpha= 0.7)
    ax.legend(loc= "upper center", bbox_to_anchor= (0.5, -0.22), ncol= 1, fontsize= 8)
    return ax.figure, ax

            ##### RESUMEN DE LOS TRONCALES #####
#Calculo de promedios de latencia, jitter y perdida maxima#
def calcularMediciones(datos, troncal_elegido):
    filtro = datos.loc[datos["troncal"] == troncal_elegido]

    med_resultantes = filtro.groupby("troncal", as_index=False).agg(
        promlatencia=("latencia", "mean"),
        promjitter=("jitter", "mean"),
        perdidamax=("perdida", "max"),
    )
    return med_resultantes

#Clasificacion de estados#
def clasificarEstados(datos, troncal_elegido):
    mediciones = calcularMediciones(datos, troncal_elegido)
    umbrallatencia= 150
    umbraljitter= 30
    umbralperdida= 1

    prom_lat = mediciones["promlatencia"].iloc[0]
    prom_jit = mediciones["promjitter"].iloc[0]
    max_per = mediciones["perdidamax"].iloc[0]

    rangolatencia = 80 <= prom_lat <= umbrallatencia
    rangojitter= 15 <= prom_jit <= umbraljitter
    if(prom_lat > umbrallatencia or prom_jit > umbraljitter
        or max_per > umbralperdida):
        estado = "Critico"
    elif rangolatencia or rangojitter:
        estado = "Alerta"
    else:
        estado = "Bueno"
    mediciones["estado"]= estado
    return mediciones

#Registro de consultas#
CantFilas = 3
def actualizar_historial(historial, datos, troncal_elegido):
    #fila_df ingresa la consulta#
    fila_df = clasificarEstados(datos, troncal_elegido)
    if fila_df.empty:
        return historial
    #nuevo_historial copia el historial anterior mientras la nueva consulta no sea la misma que una consultada anteriormente#
    nuevo_historial = []
    for item in historial:
        if item["troncal"].iloc[0] != troncal_elegido:
            nuevo_historial.append(item)
    #Se agrega la nueva consulta#
    nuevo_historial.append(fila_df)
    #Se borra la ultima mas antigua si la cantidad de consultas supera la cantidad maxima de consultas#
    while len(nuevo_historial) > CantFilas:
        nuevo_historial.pop(0)
    return nuevo_historial

#Edita la tabla y se agrega el historial#
def pintar_tabla(tabla,historial,cantFilas=3):
    for indiceFila in range(cantFilas):
        if indiceFila < len(historial):
            fila = historial[indiceFila]
#Muestra los valores obtenidos#
            valores = [
                str(fila["troncal"].iloc[0]),
                f"{fila['promlatencia'].iloc[0]:.2f}" if pd.notna(fila["promlatencia"].iloc[0]) else "-",
                f"{fila['promjitter'].iloc[0]:.2f}" if pd.notna(fila["promjitter"].iloc[0]) else "-",
                f"{fila['perdidamax'].iloc[0]:.2f}" if pd.notna(fila["perdidamax"].iloc[0]) else "-",
                str(fila["estado"].iloc[0])
            ]
#Cambia el color de la celda dependiendo del estado#
            for indiceColumna, texto in enumerate(valores):
                item = QTableWidgetItem(texto)
                if indiceColumna == 4:
                    if texto == "Critico":
                        item.setBackground(QColor("#f8d7da"))
                        item.setForeground(QColor("#842029"))
                    elif texto == "Alerta":
                        item.setBackground(QColor("#fff3cd"))
                        item.setForeground(QColor("#664d03"))
                    elif texto == "Bueno":
                        item.setBackground(QColor("#d1e7dd"))
                        item.setForeground(QColor("#0f5132"))
                tabla.setItem(indiceFila,indiceColumna,item)
#Si no hay consultas la fila queda vacia#
        else:
            for indiceColumna in range(tabla.columnCount()):
                tabla.setItem(indiceFila, indiceColumna,QTableWidgetItem(""))

            ##### INFORME DE LOS TRONCALES #####
def relacionar_calidad_cantidad(df_troncal):
    umbrallatencia= 150
    umbraljitter= 30
    umbralperdida= 1
    
    cond_lat = df_troncal["latencia"].gt(umbrallatencia).fillna(False)
    cond_jit = df_troncal["jitter"].gt(umbraljitter).fillna(False)
    cond_per = df_troncal["perdida"].gt(umbralperdida).fillna(False)

    malaCalidad = (cond_lat | cond_jit | cond_per)

    llamadas_con_fallas = df_troncal.loc[malaCalidad, "llamadas"].dropna()
    llamadas_sin_fallas = df_troncal.loc[~malaCalidad, "llamadas"].dropna()

    promFallas = llamadas_con_fallas.mean() if not llamadas_con_fallas.empty else None
    promSinFallas = llamadas_sin_fallas.mean() if not llamadas_sin_fallas.empty else None
    if promFallas is not None and promSinFallas is not None:
       if promFallas > promSinFallas:
          conclusion = "Las fallas suelen ocurrir con mayor cantidad de llamadas"
       elif promFallas < promSinFallas:
           conclusion = "Las fallas ocurren incluso con menor cantidad de llamadas"
       else:
           conclusion = "Las fallas son independientes de la cantidad de llamadas"
    else:
        if promFallas is not None:
            conclusion = "Todas las llamadas presentaron fallas"
        else:
            conclusion = "No se registraron fallas en este troncal"
    nombre_troncal = df_troncal["troncal"].iloc[0]
    return f"{nombre_troncal}: {conclusion}"

class AnalizadorApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        self.historial = []
        
        self.ui.menu_troncal.addItems([f"T{i:02d} - Troncal {i}" for i in range(1,9)])

        columnas = ["Troncal", "Latencia prom. (ms)", "JItter prom. (ms)", "Perdida max (%)", "Estado"]
        self.ui.tabla.setColumnCount(len(columnas))
        self.ui.tabla.setHorizontalHeaderLabels(columnas)
        self.ui.tabla.setRowCount(CantFilas)
        
        encab_h = self.ui.tabla.horizontalHeader()
        encab_h.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        encab_v = self.ui.tabla.verticalHeader()
        encab_v.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        
        self.fig1, self.ax1 = plt.subplots()
        self.canvas1 = FigureCanvasQTAgg(self.fig1)
        
        self.fig2, self.ax2 = plt.subplots()
        self.canvas2 = FigureCanvasQTAgg(self.fig2)
        
        self.fig3, self.ax3 = plt.subplots()
        self.canvas3 = FigureCanvasQTAgg(self.fig3)
        
        for widget_cont, canvas in (
            (self.ui.cont_lat, self.canvas1),
            (self.ui.cont_perdida, self.canvas2),
            (self.ui.cont_llamadas, self.canvas3)
        ):
            layout_graficos = QVBoxLayout(widget_cont)
            layout_graficos.setContentsMargins(0,0,0,0)
            layout_graficos.addWidget(canvas)
            
        self.configurar_lista_problemas()
        self.ui.boton_analizar.clicked.connect(self.actualizar_interfaz)
        self.cargar_lista_problemas()
        self.actualizar_interfaz()
                
    def configurar_lista_problemas(self):
        self.ui.lista_problemas.setWordWrap(True)
        self.ui.lista_problemas.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.ui.lista_problemas.setSpacing(4)
                
    def cargar_lista_problemas(self):
        self.ui.lista_problemas.clear()
        for _, sub_df in datos.groupby("troncal"):
            if not sub_df.empty:
                texto = relacionar_calidad_cantidad(sub_df).lstrip("• ").strip()
                self.ui.lista_problemas.addItem(f"• {texto}")
            self.ui.lista_problemas.doItemsLayout()

        
    def actualizar_interfaz(self):
        texto = self.ui.menu_troncal.currentText()
        if not texto:
            return
        
        troncal_elegido = texto.split("-")[0].strip()
        df_troncal = (
            datos.loc[datos["troncal"] == troncal_elegido].sort_values("timestamp").reset_index(drop=True)
        )
        if df_troncal.empty:
            return 
        
        tiempo = df_troncal["timestamp"]
        latencia = df_troncal["latencia"]
        jitter = df_troncal["jitter"]
        perdida = df_troncal["perdida"]
        llamadas = df_troncal["llamadas"]
        
        graficolatencia_jitter(troncal_elegido, tiempo, latencia, jitter, ax = self.ax1)
        grafico_perdida(tiempo, perdida, ax = self.ax2)
        grafico_llamadas(tiempo, llamadas, ax = self.ax3)
        
        for fig, canvas in (
            (self.fig1, self.canvas1),
            (self.fig2, self.canvas2),
            (self.fig3, self.canvas3)
        ):
            fig.subplots_adjust(left=0.075, right=0.985, top=0.88, bottom=0.28)
            canvas.draw()
        
        self.historial = actualizar_historial(self.historial, datos, troncal_elegido)
        pintar_tabla(self.ui.tabla, self.historial, CantFilas)
        
app = QApplication(sys.argv)
ventana = AnalizadorApp()
ventana.show()
sys.exit(app.exec())
