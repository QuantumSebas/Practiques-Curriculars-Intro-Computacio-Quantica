#!/usr/bin/env python
# coding: utf-8

# In[5]:


import numpy as np
import matplotlib.pyplot as plt
from qibo import models, gates

# Configuración de los registros
n_query = 7
query_register = list(range(n_query))
n_aux = 2
aux = list(range(n_query, n_query + n_aux))
out = [n_query + n_aux]
total_qubits = n_query + n_aux + 1

def oracle_operator(c):
    # qml.MultiControlledX(wires=[query_register[0],query_register[6]]+out)
    c.add(gates.X(out[0]).controlled_by(query_register[0], query_register[6]))

    # qml.MultiControlledX(wires=query_register[2:6]+[aux[0]])
    c.add(gates.X(aux[0]).controlled_by(*query_register[2:6]))

    for i in query_register[2:6]:
        c.add(gates.X(i))

    c.add(gates.X(aux[1]).controlled_by(*query_register[0:4]))
    c.add(gates.X(aux[0]).controlled_by(*query_register[2:6]))

    c.add(gates.X(aux[0]))
    c.add(gates.X(out[0]).controlled_by(query_register[0], query_register[6], *aux))
    c.add(gates.X(aux[0]))

    c.add(gates.X(aux[1]))
    c.add(gates.X(out[0]).controlled_by(query_register[0], query_register[6], *aux))
    c.add(gates.X(aux[1]))

    for i in aux:
        c.add(gates.X(i))
    c.add(gates.X(out[0]).controlled_by(query_register[0], query_register[6], *aux))
    for i in aux:
        c.add(gates.X(i))

    c.add(gates.X(aux[0]).controlled_by(*query_register[2:6]))
    c.add(gates.X(aux[1]).controlled_by(*query_register[0:4]))

    for i in query_register[2:6]:
        c.add(gates.X(i))
    c.add(gates.X(aux[0]).controlled_by(*query_register[2:6]))

    c.add(gates.X(query_register[2]))
    c.add(gates.X(out[0]).controlled_by(*query_register))
    c.add(gates.X(query_register[2]))

    c.add(gates.X(query_register[3]))
    c.add(gates.X(out[0]).controlled_by(*query_register))
    c.add(gates.X(query_register[3]))

def diffusion_operator(c):
    for i in query_register:
        c.add(gates.H(i))
        c.add(gates.X(i))

    c.add(gates.H(query_register[-1]))
    c.add(gates.X(query_register[-1]).controlled_by(*query_register[:-1]))
    c.add(gates.H(query_register[-1]))

    for i in query_register:
        c.add(gates.X(i))
        c.add(gates.H(i))

# Crear el circuito
circuit = models.Circuit(total_qubits)

# Inicialización (Superposición y estado |-> en out)
for i in query_register:
    circuit.add(gates.H(i))
for i in aux:
    circuit.add(gates.X(i))

circuit.add(gates.X(out[0]))
circuit.add(gates.H(out[0]))

# Aplicar Oráculo y Difusión
oracle_operator(circuit)
diffusion_operator(circuit)

# Ejecución
result = circuit(nshots=1000)

# En Qibo, para obtener probabilidades de un subconjunto de qubits:
# Como pedías range(n_query-1) que es de 0 a 5:
target_wires = list(range(n_query - 1))
probs = result.probabilities(qubits=target_wires)

# Graficar
num_qubits_plot = len(target_wires)
states = [format(i, f"0{num_qubits_plot}b") for i in range(len(probs))]

plt.figure(figsize=(12, 6))
plt.bar(states, probs)
plt.xticks(rotation=90)
plt.xlabel("Estado computacional")
plt.ylabel("Probabilidad")
plt.title("Histograma de probabilidades (Qibo)")
plt.show()

