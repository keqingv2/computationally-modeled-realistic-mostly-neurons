#i_ca = electrical current carried by ca
#cai = ca levels inside the cell
#dt = time passage between one update and the next
#ca_frac = fraction of incoming ca that is free

#influx turns i_ca into rate of concentration change
#drain uses exponential decay to remove ca the further its above rest

import numpy

faraday = 96485.0

class CalciumTracker:
    def __init__(self, ca_frac, decay, depth=0.1, resting=0.0001):
        self.ca_frac = ca_frac        
        self.decay = decay        # ms
        self.depth = depth        # um
        self.resting = resting    # mM

    def update(self, cai, i_ca, dt):
        influx = -10000 * i_ca * self.ca_frac / (2 * faraday * self.depth)   
        drain = (cai - self.resting) / self.decay                          
        new_cai = max(cai + dt * (influx - drain), 0.0) #new ca level
        return new_cai