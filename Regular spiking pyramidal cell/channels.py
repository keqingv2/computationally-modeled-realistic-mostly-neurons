import torch as torch 
import numpy as np
import matplotlib as mpl

#v = voltage, k_channel = potassium channel, na_channel = sodium channel, 
#ca_channel = calcium channel, ca_act_k_channel = calcium activated potassium channel
#formula: current, rates, gates, conductance
#m = activation gate, h = inactivation gate, z = calcium level gate
#rates = How a gate behaves at a certain voltage, 2 outputs = Inf, Tau
#gbar = maximum conductance
#inf = target openness the gate moves toward set by voltage/ions
#tau = speed of gate


reversal_voltage = -85

class Channel:
    def __init__(self, name, gates, reversal_voltage):
        self.name = name
        self.gates = gates
        self.reversal_voltage = reversal_voltage

    def rates(self, v, cai): 
        raise NotImplementedError #each channel writes differently

    def conductance(self, gbar, **gates):
        raise NotImplementedError #each channel writes differently
 
    def current(self, v, gbar, **gates):
        return self.conductance(gbar, **gates) * (v - self.reversal_voltage) 


#potassium channels

class k_channel(Channel):
    def __init__(self, name, gates):
        super().__init__(name, gates, reversal_voltage = -85)

class SKv3_1(k_channel):
    def __init__(self):
        super().__init__('SKv3_1', ('m',))

    def conductance(self, gbar, m):
        return gbar * m

class K_Tst(k_channel):
    def __init__(self):
        super().__init__('K_Tst', ('m', 'h'))

    def conductance(self, gbar, m, h):
        return gbar * m**4 * h

class K_Pst(k_channel):
    def __init__(self):
        super().__init__('K_Pst', ('m', 'h'))

    def conductance(self, gbar, m, h):
        return gbar * m**2 * h

class Im(k_channel):
    def __init__(self):
        super().__init__('Im', ('m',))

    def conductance(self, gbar, m):
        return gbar * m

class SK_E2(k_channel): #uses accumulated calcium levels as input
    def __init__(self):
        super().__init__('SK_E2', ('z',))

    def rates(v, cai):
        if cai <1e-7:
            cai = cai + 1e-7 #avoid / by 0
        z_inf = 1 / (1 + (0.00043 / cai) ** 4.8) 
        z_tau = 1.0 #always 1.0ms
        return {'z': (z_inf, z_tau)}
        
    def conductance(self, gbar, z):
        return gbar * z


#sodium channels

class na_channel(Channel):
    def __init__(self, name, gates):
        super.__init__(name, gates, reversal_voltage = -85)

class NaTa_t(na_channel):
    def __init__(self):
        super().__init__('NaTa_t', ('m','h'))

    def conductance(self, gbar, m, h):
        return gbar * m**3 * h

class Nap_Et2(na_channel):
    def __init(self):
        super().__init__('Nap_Et2', 'm', 'h')

    def conductance(self, gbar, m, h):
        return gbar * m**3 * h


#calcium channels

class ca_channel(Channel):
    def __init__(self, name, gates):
        super().__init__(name, gates, reversal_voltage = -85)

class Ca_HVA(ca_channel):
    def __init__(self):
        super.__init__('Ca_HVA', ('m', 'h'))

    def conductance(self, gbar, m, h):
        return gbar * m**2 * h

    

class Ca_LVAst(ca_channel):
    def __init__(self):
        super.__init__('Ca_LVAst', ('m', 'h'))

    def conductance(self, gbar, m, h):
        return gbar * m**2 * h


#HCN channel

class Ih(Channel):
    def __init__(self):
        super().__init__('Ih', ('m',), reversal_voltage=-45)

    def conductance(self, gbar, m):
        return gbar * m


#Leak channels 

class Leak(Channel):
    def __init__(self):
        super().__init__('Leak', (), reversal_voltage=-90)

    def conductance(self, gbar):
        return gbar







        
