import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt



# variaveis fuzzy de entrada
temp_int = ctrl.Antecedent(np.arange(0, 41, 1), 'temp_int') # 0 a 40 graus
temp_ext = ctrl.Antecedent(np.arange(0, 41, 1), 'temp_ext') # 0 a 40 graus
umidade = ctrl.Antecedent(np.arange(0, 101, 1), 'umidade') # 0 a 100%

# Definindo as variáveis fuzzy de saída
temp_ar = ctrl.Consequent(np.arange(16, 29, 0.1), 'temp_ar') # 16 a 28 graus
vel_vent = ctrl.Consequent(np.arange(1, 4, 0.1), 'vel_vent') # 1 a 3
dir_ar = ctrl.Consequent(np.arange(1, 4, 0.1), 'dir_ar') # 1 a 3 sendo 1 rosto, 2 parabrisa, 3 pes

# Funções de pertinência para temperatura interna
temp_int['frio'] = fuzz.trapmf(temp_int.universe, [0, 0, 15, 20])     
temp_int['confortavel'] = fuzz.trimf(temp_int.universe, [18, 22.5, 27])    
temp_int['quente'] = fuzz.trapmf(temp_int.universe, [25, 30, 40, 40])


# Funções de pertinência para temperatura externa
temp_ext['frio'] = fuzz.trapmf(temp_ext.universe, [0, 0, 10, 15])
temp_ext['moderado'] = fuzz.trimf(temp_ext.universe, [13, 20, 27])
temp_ext['quente'] = fuzz.trapmf(temp_ext.universe, [25, 30, 40, 40])

# Funções de pertinência para umidade interna
umidade['baixa'] = fuzz.trapmf(umidade.universe, [0, 0, 20, 30])
umidade['media'] = fuzz.trimf(umidade.universe, [25, 45, 65])
umidade['alta'] = fuzz.trapmf(umidade.universe, [60, 70, 100, 100])

# Funções de pertinência para temperatura do ar
temp_ar['frio'] = fuzz.trimf(temp_ar.universe, [16, 18, 20])
temp_ar['moderado'] = fuzz.trimf(temp_ar.universe, [19, 22, 25])
temp_ar['quente'] = fuzz.trimf(temp_ar.universe, [24, 26, 28])

# Funções de pertinência para velocidade da ventilação
vel_vent['fraca'] = fuzz.trimf(vel_vent.universe, [1, 1, 1.5])
vel_vent['media'] = fuzz.trimf(vel_vent.universe, [1.5, 2, 2.5])
vel_vent['forte'] = fuzz.trimf(vel_vent.universe, [2.5, 3, 3])

# Funções de pertinência para direção do ar
dir_ar['rosto'] = fuzz.trimf(dir_ar.universe, [1, 1, 1.5])
dir_ar['parabrisa'] = fuzz.trimf(dir_ar.universe, [1.5, 2, 2.5])
dir_ar['pes'] = fuzz.trimf(dir_ar.universe, [2.5, 3, 3])

# Definimos 27 regras fuzzy
regras = [
    # Temperatura interna fria
    ctrl.Rule(temp_int['frio'] & temp_ext['frio'] & umidade['baixa'], 
              [temp_ar['quente'], vel_vent['fraca'], dir_ar['pes']]),
    ctrl.Rule(temp_int['frio'] & temp_ext['frio'] & umidade['media'], 
              [temp_ar['quente'], vel_vent['media'], dir_ar['pes']]),
    ctrl.Rule(temp_int['frio'] & temp_ext['frio'] & umidade['alta'], 
              [temp_ar['quente'], vel_vent['media'], dir_ar['parabrisa']]),
    ctrl.Rule(temp_int['frio'] & temp_ext['moderado'] & umidade['baixa'], 
              [temp_ar['quente'], vel_vent['media'], dir_ar['pes']]),
    ctrl.Rule(temp_int['frio'] & temp_ext['moderado'] & umidade['media'], 
              [temp_ar['quente'], vel_vent['media'], dir_ar['pes']]),
    ctrl.Rule(temp_int['frio'] & temp_ext['moderado'] & umidade['alta'], 
              [temp_ar['quente'], vel_vent['forte'], dir_ar['parabrisa']]),
    ctrl.Rule(temp_int['frio'] & temp_ext['quente'] & umidade['baixa'], 
              [temp_ar['quente'], vel_vent['forte'], dir_ar['pes']]),
    ctrl.Rule(temp_int['frio'] & temp_ext['quente'] & umidade['media'], 
              [temp_ar['quente'], vel_vent['forte'], dir_ar['pes']]),
    ctrl.Rule(temp_int['frio'] & temp_ext['quente'] & umidade['alta'], 
              [temp_ar['quente'], vel_vent['forte'], dir_ar['parabrisa']]),
    
    # Temperatura interna confortável
    ctrl.Rule(temp_int['confortavel'] & temp_ext['frio'] & umidade['baixa'], 
              [temp_ar['moderado'], vel_vent['fraca'], dir_ar['rosto']]),
    ctrl.Rule(temp_int['confortavel'] & temp_ext['frio'] & umidade['media'], 
              [temp_ar['moderado'], vel_vent['fraca'], dir_ar['rosto']]),
    ctrl.Rule(temp_int['confortavel'] & temp_ext['frio'] & umidade['alta'], 
              [temp_ar['moderado'], vel_vent['media'], dir_ar['parabrisa']]),
    ctrl.Rule(temp_int['confortavel'] & temp_ext['moderado'] & umidade['baixa'], 
              [temp_ar['moderado'], vel_vent['fraca'], dir_ar['rosto']]),
    ctrl.Rule(temp_int['confortavel'] & temp_ext['moderado'] & umidade['media'], 
              [temp_ar['moderado'], vel_vent['fraca'], dir_ar['rosto']]),
    ctrl.Rule(temp_int['confortavel'] & temp_ext['moderado'] & umidade['alta'], 
              [temp_ar['moderado'], vel_vent['media'], dir_ar['parabrisa']]),
    ctrl.Rule(temp_int['confortavel'] & temp_ext['quente'] & umidade['baixa'], 
              [temp_ar['frio'], vel_vent['media'], dir_ar['rosto']]),
    ctrl.Rule(temp_int['confortavel'] & temp_ext['quente'] & umidade['media'], 
              [temp_ar['frio'], vel_vent['media'], dir_ar['rosto']]),
    ctrl.Rule(temp_int['confortavel'] & temp_ext['quente'] & umidade['alta'], 
              [temp_ar['frio'], vel_vent['forte'], dir_ar['parabrisa']]),
    
    # Temperatura interna quente
    ctrl.Rule(temp_int['quente'] & temp_ext['frio'] & umidade['baixa'], 
              [temp_ar['frio'], vel_vent['forte'], dir_ar['rosto']]),
    ctrl.Rule(temp_int['quente'] & temp_ext['frio'] & umidade['media'], 
              [temp_ar['frio'], vel_vent['forte'], dir_ar['rosto']]),
    ctrl.Rule(temp_int['quente'] & temp_ext['frio'] & umidade['alta'], 
              [temp_ar['frio'], vel_vent['forte'], dir_ar['parabrisa']]),
    ctrl.Rule(temp_int['quente'] & temp_ext['moderado'] & umidade['baixa'], 
              [temp_ar['frio'], vel_vent['media'], dir_ar['rosto']]),
    ctrl.Rule(temp_int['quente'] & temp_ext['moderado'] & umidade['media'], 
              [temp_ar['frio'], vel_vent['media'], dir_ar['rosto']]),
    ctrl.Rule(temp_int['quente'] & temp_ext['moderado'] & umidade['alta'], 
              [temp_ar['frio'], vel_vent['forte'], dir_ar['parabrisa']]),
    ctrl.Rule(temp_int['quente'] & temp_ext['quente'] & umidade['baixa'], 
              [temp_ar['frio'], vel_vent['media'], dir_ar['rosto']]),
    ctrl.Rule(temp_int['quente'] & temp_ext['quente'] & umidade['media'], 
              [temp_ar['frio'], vel_vent['media'], dir_ar['rosto']]),
    ctrl.Rule(temp_int['quente'] & temp_ext['quente'] & umidade['alta'], 
              [temp_ar['frio'], vel_vent['forte'], dir_ar['parabrisa']]),
]

# Criando o sistema de controle fuzzy
sistema_controle = ctrl.ControlSystem(regras)
simulador = ctrl.ControlSystemSimulation(sistema_controle)


# Interface gráfica com Tkinter
def calcular():
    try:
        # Obtendo valores dos sliders
        temp_int_val = float(slider_temp_int.get())
        temp_ext_val = float(slider_temp_ext.get())
        umidade_val = float(slider_umidade.get())
        
        # Definindo entradas para o simulador
        simulador.input['temp_int'] = temp_int_val
        simulador.input['temp_ext'] = temp_ext_val
        simulador.input['umidade'] = umidade_val
        
        # Computando resultados
        simulador.compute()
        
        # Exibindo resultados
        temp_ar_val = simulador.output['temp_ar']
        vel_vent_val = simulador.output['vel_vent']
        dir_ar_val = simulador.output['dir_ar']
        
        # Convertendo valores para texto descritivo
        vel_vent_texto = 'Fraca' if vel_vent_val <= 1.5 else 'Média' if vel_vent_val <= 2.5 else 'Forte'
        dir_ar_texto = 'Rosto' if dir_ar_val <= 1.5 else 'Para-brisa' if dir_ar_val <= 2.5 else 'Pés'
        
        # Atualizando labels
        label_resultado_temp_ar.config(text=f"Temperatura do Ar: {temp_ar_val:.1f} °C")
        label_resultado_vel_vent.config(text=f"Velocidade da Ventilação: {vel_vent_texto}")
        label_resultado_dir_ar.config(text=f"Direção do Ar: {dir_ar_texto}")
    except Exception as e:
        label_resultado_temp_ar.config(text="Erro no cálculo")
        label_resultado_vel_vent.config(text="")
        label_resultado_dir_ar.config(text="")

# Criando janela principal
janela = tk.Tk()
janela.title("Sistema Fuzzy - Ar-Condicionado do Carro")
janela.geometry("400x500")

# Labels e sliders para entradas
tk.Label(janela, text="Temperatura Interna (°C):").pack(pady=5)
slider_temp_int = tk.Scale(janela, from_=0, to=40, orient=tk.HORIZONTAL, resolution=1)
slider_temp_int.set(22)
slider_temp_int.pack()

tk.Label(janela, text="Temperatura Externa (°C):").pack(pady=5)
slider_temp_ext = tk.Scale(janela, from_=0, to=40, orient=tk.HORIZONTAL, resolution=1)
slider_temp_ext.set(20)
slider_temp_ext.pack()

tk.Label(janela, text="Umidade Interna (%):").pack(pady=5)
slider_umidade = tk.Scale(janela, from_=0, to=100, orient=tk.HORIZONTAL, resolution=1)
slider_umidade.set(50)
slider_umidade.pack()

# Botão para calcular
botao_calcular = tk.Button(janela, text="Calcular", command=calcular)
botao_calcular.pack(pady=20)

# Labels para resultados
label_resultado_temp_ar = tk.Label(janela, text="Temperatura do Ar: -")
label_resultado_temp_ar.pack(pady=10)
label_resultado_vel_vent = tk.Label(janela, text="Velocidade da Ventilação: -")
label_resultado_vel_vent.pack(pady=10)
label_resultado_dir_ar = tk.Label(janela, text="Direção do Ar: -")
label_resultado_dir_ar.pack(pady=10)

x_dir_ar = np.arange(1, 4, 0.1)

rosto = fuzz.trimf(x_dir_ar, [1, 1, 1.5])
parabrisa = fuzz.trimf(x_dir_ar, [1.5, 2, 2.5])
pes = fuzz.trimf(x_dir_ar, [2.5, 3, 3])

plt.figure(figsize=(8, 5))
plt.plot(x_dir_ar, rosto, label='Rosto')
plt.plot(x_dir_ar, parabrisa, label='Para-brisa')
plt.plot(x_dir_ar, pes, label='Pés')
plt.title('Funções de Pertinência - Direção do Ar')
plt.xlabel('Direção (1=Rosto, 2=Para-brisa, 3=Pés)')
plt.ylabel('Grau de Pertinência')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()


janela.mainloop()