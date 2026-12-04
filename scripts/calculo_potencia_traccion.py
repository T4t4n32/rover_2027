#!/usr/bin/env python3
"""
Cálculo Terramecánico y de Potencia de Tracción — ROVER YODA 6379
Fase RUP: Elaboration (Gate G1)
Propósito: Determinar torque motor requerido, potencia de arrastre en arena/tierra y autonomía real de batería.
"""

import math

def calcular_traccion():
    print("=" * 65)
    print("  ANÁLISIS TERRinterface MECÁNICO Y CONSUMO: ROVER YODA 6379")
    print("=" * 65)
    
    # 1. Parámetros del Rover
    masa_total_kg = 15.0       # Masa estimada con estructura, cómputo, sinfín y batería (kg)
    g = 9.81                   # Gravedad (m/s^2)
    peso_N = masa_total_kg * g # Peso (N)
    num_ruedas = 4             # Configuración 4WD
    radio_rueda_m = 0.055      # Radio de rueda = 55 mm (Diámetro 110 mm)
    velocidad_ms = 0.10        # Velocidad en pista: 10 cm/s (Recorre 6 m en 60 s)
    pendiente_grados = 10.0    # Pendiente máxima de montículo en pista (grados)
    theta = math.radians(pendiente_grados)
    
    # 2. Parámetros de Suelo (Terramecánica - Modelo Bekker simplificado)
    # Suelo suelto de arena y gravilla
    coef_resistencia_rodadura_f = 0.18 # Alto en arena no consolidada (0.15 - 0.25)
    
    # Fuerzas que se oponen al movimiento
    # F_rodadura = f * N * cos(theta)
    # F_pendiente = W * sin(theta)
    # F_aceleracion = m * a (despreciable a velocidad constante)
    F_rodadura = coef_resistencia_rodadura_f * peso_N * math.cos(theta)
    F_pendiente = peso_N * math.sin(theta)
    F_traccion_total = F_rodadura + F_pendiente
    
    # Margen de seguridad por virajes / atasco temporal (Factor de servicio = 1.4)
    F_diseno = F_traccion_total * 1.4
    
    # Torque total en los ejes de salida
    Torque_total_Nm = F_diseno * radio_rueda_m
    Torque_por_motor_Nm = Torque_total_Nm / num_ruedas
    Torque_por_motor_kgcm = Torque_por_motor_Nm * 10.197
    
    # Potencia mecánica requerida
    omega_rads = velocidad_ms / radio_rueda_m
    RPM_rueda = (omega_rads * 60) / (2 * math.pi)
    Potencia_mecanica_W = F_diseno * velocidad_ms
    
    # Eficiencia de la transmisión / reductora (metálica planetaria ~ 70%)
    eficiencia = 0.70
    Potencia_electrica_motores_W = Potencia_mecanica_W / eficiencia
    
    # Corriente de consumo a 12V
    V_bat = 11.1 # Tensión nominal LiPo 3S
    I_traccion_A = Potencia_electrica_motores_W / V_bat
    
    # Consumo de la electrónica de abordo
    P_rpi_W = 7.5      # Raspberry Pi 4/5 bajo carga media
    P_esp32_sens_W = 2.0 # ESP32 + sensores + cámara
    P_total_rover_W = Potencia_electrica_motores_W + P_rpi_W + P_esp32_sens_W
    I_total_rover_A = P_total_rover_W / V_bat
    
    # Autonomía con batería de 4000 mAh (4.0 Ah) al 80% de profundidad de descarga (DoD)
    Capacidad_util_Ah = 4.0 * 0.80
    Autonomia_horas = Capacidad_util_Ah / I_total_rover_A
    Autonomia_minutos = Autonomia_horas * 60
    
    print(f"\n[1] DINÁMICA DE TRACCIÓN (Masa: {masa_total_kg} kg | Pendiente: {pendiente_grados}°)")
    print(f" - Fuerza de tracción requerida (con FS 1.4): {F_diseno:.2f} N")
    print(f" - Torque TOTAL requerido en ejes:           {Torque_total_Nm:.2f} N.m")
    print(f" - Torque REQUERIDO POR MOTOR:              {Torque_por_motor_Nm:.2f} N.m ({Torque_por_motor_kgcm:.2f} kg.cm)")
    print(f" - Velocidad angular de rueda:               {RPM_rueda:.1f} RPM")
    
    print(f"\n[2] POTENCIA Y CONSUMO ELÉCTRICO")
    print(f" - Potencia mecánica de avance:             {Potencia_mecanica_W:.2f} W")
    print(f" - Potencia eléctrica tracción (eta 70%):   {Potencia_electrica_motores_W:.2f} W")
    print(f" - Corriente de tracción continua (11.1V):   {I_traccion_A:.2f} A")
    print(f" - Potencia total rover (con Pi + ESP32):    {P_total_rover_W:.2f} W")
    print(f" - Corriente TOTAL del sistema:             {I_total_rover_A:.2f} A")
    
    print(f"\n[3] AUTONOMÍA EN PISTA (Batería LiPo 3S 4000 mAh)")
    print(f" - Tiempo de operación continuo estimado:   {Autonomia_minutos:.1f} minutos")
    print(f" - Consumo por recorrido de 6m (60 s):      {(I_total_rover_A * (60/3600)):.3f} Ah (solo el 3% de la batería!)")
    print("=" * 65)

if __name__ == '__main__':
    calcular_traccion()
EOF && python3 /home/t4t4n32/Documents/rover_2027/scripts/calculo_potencia_traccion.py
