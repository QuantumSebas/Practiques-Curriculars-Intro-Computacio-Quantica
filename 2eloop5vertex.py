#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pennylane as qml
from pennylane import numpy as np
import matplotlib.pyplot as plt
from collections import Counter


# In[6]:


n_query=5
query_register=list(range(n_query))
n_aux=3
aux=list(range(n_query,n_query+n_aux))
out=[n_query+n_aux]
all_wires=query_register+aux+out

dev=qml.device('default.qubit',all_wires)

def oracle_operator():
    qml.MultiControlledX(wires=[query_register[0]]+query_register[3:5]+[aux[0]])
    qml.MultiControlledX(wires=query_register[1:5]+[aux[1]])
    for i in query_register[1:5]:
        qml.PauliX(wires=i)
    #Cal posar justament estos dos despues de les X gates perque realment volem els elements amb 0
    qml.MultiControlledX(wires=query_register[1:5]+[aux[1]])
    qml.MultiControlledX(wires=query_register[0:3]+[aux[2]])

    qml.MultiControlledX(wires=[query_register[0]]+aux+out)

    qml.MultiControlledX(wires=query_register[0:3]+[aux[2]])
    qml.MultiControlledX(wires=query_register[1:5]+[aux[1]])
    for i in query_register[1:5]:
        qml.PauliX(wires=i)
    qml.MultiControlledX(wires=query_register[1:5]+[aux[1]])
    qml.MultiControlledX(wires=[query_register[0]]+query_register[3:5]+[aux[0]])

def diffusion_operator():
    for i in query_register:
        qml.Hadamard(wires=i)
        qml.PauliX(wires=i)
    qml.Hadamard(wires=n_query-1)
    qml.MultiControlledX(wires=query_register)
    qml.Hadamard(wires=n_query-1)
    for i in query_register:
        qml.PauliX(wires=i)
        qml.Hadamard(wires=i)

def diffusion_operator1():
    for i in query_register:
        qml.Hadamard(wires=i)
        qml.PauliX(wires=i)
    qml.MultiControlledX(wires=query_register+out)
    for i in query_register:
        qml.PauliX(wires=i)
        qml.Hadamard(wires=i)
    qml.PauliX(wires=out)


@qml.qnode(dev,shots=10000)
def quantum_circuit():
    for i in query_register:
        qml.Hadamard(wires=i)
    for i in aux:
        qml.PauliX(wires=i)
    qml.PauliX(wires=out)
    qml.Hadamard(wires=out)
    oracle_operator()
    diffusion_operator1()
    return qml.sample(wires=query_register)

samples=quantum_circuit()
bitstrings = ["".join(map(str, s)) for s in samples]
counts = Counter(bitstrings)

print("Counts:", counts)
states = sorted(counts.keys())
frequencies = [counts[s] for s in states]

plt.bar(states, frequencies)
plt.xlabel("Bitstring")
plt.ylabel("Counts")
plt.title("Measurement Histogram")
plt.savefig('histograma2loop5.png')
plt.show()



# In[5]:


print(qml.draw_mpl(quantum_circuit)())
plt.savefig('circuit2loop5prop.png')


# In[18]:


quantum_circuit()


# In[23]:


n_query=4
query_register=list(range(n_query))
n_aux=3
aux=list(range(n_query,n_query+n_aux))
out=[n_query+n_aux]
all_wires=query_register+aux+out

dev=qml.device('default.qubit',all_wires)

@qml.qnode(dev)
def diffusion_operator():
    for i in query_register:
        qml.Hadamard(wires=i)
        qml.PauliX(wires=i)
    qml.Hadamard(wires=n_query-1)
    qml.MultiControlledX(wires=query_register)
    qml.Hadamard(wires=n_query-1)
    for i in query_register:
        qml.PauliX(wires=i)
        qml.Hadamard(wires=i)
    pass




# In[24]:


print(qml.draw_mpl(diffusion_operator)())


# In[ ]:




