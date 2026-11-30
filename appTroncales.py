import pandas as pd 
import matplotlib.pyplot as plt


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
    ax.set_ylim(bottom=0)
    ax.grid(True, linestyle="-", color= "gray", alpha= 0.7)
    ax.legend(loc= "upper center", bbox_to_anchor= (0.5, -0.22), ncol= 1, fontsize= 8)
    return ax.figure, ax



            ##### RESUMEN DE LOS TRONCALES #####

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