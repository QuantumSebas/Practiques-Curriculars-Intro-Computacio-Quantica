#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import matplotlib.pyplot as plt
from qibo import models, gates

# Configuración de bits
n_bits = 2
query = [0, 1]
aux = [2]
out = [3]
total_qubits = n_bits + len(aux) + len(out)

# Crear el objeto circuito
c = models.Circuit(total_qubits)

def inicialization_operator(circuit):
    for i in query:
        circuit.add(gates.H(i))
    for i in aux:
        circuit.add(gates.X(i))
    for i in out:
        circuit.add(gates.X(i))
        circuit.add(gates.H(i))

def oracle_operator(circuit):
    circuit.add(gates.CNOT(query[0], aux[0]))
    circuit.add(gates.CNOT(query[1], aux[0]))
    # MultiControlledX en Qibo: gates.X(target).controlled_by(*controls)
    circuit.add(gates.X(out[0]).controlled_by(query[0], aux[0]))
    circuit.add(gates.CNOT(query[1], aux[0]))
    circuit.add(gates.CNOT(query[0], aux[0]))

def difusion_operator(circuit):
    for i in query:
        circuit.add(gates.H(i))
        circuit.add(gates.X(i))

    circuit.add(gates.H(query[1]))
    circuit.add(gates.CNOT(query[0], query[1]))
    circuit.add(gates.H(query[1]))

    for i in query:
        circuit.add(gates.X(i))
        circuit.add(gates.H(i))

# Construir el circuito
inicialization_operator(c)
oracle_operator(c)
difusion_operator(c)

# Ejecutar el circuito
result = c()

# Obtener probabilidades de los qubits de consulta (query)
# Qibo permite extraer las probabilidades marginales fácilmente
probs = result.probabilities(qubits=query)

# --- Visualización ---

# Crear etiquetas de estados computacionales
states = [format(i, f"0{n_bits}b") for i in range(len(probs))]

# Graficar histograma
plt.figure(figsize=(8, 5))
plt.bar(states, probs, color='skyblue')
plt.xlabel("Estado computacional")
plt.ylabel("Probabilidad")
plt.title("Histograma de probabilidades (Qibo)")
plt.savefig('2vertexsHistograma.png')
plt.show()


# In[ ]:




