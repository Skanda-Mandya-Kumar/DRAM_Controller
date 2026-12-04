class Bank:
    def __init__(self, trcd=14, trp=14, tcl=14):
        if min(trcd,trp,tcl)<1: raise ValueError("timing")
        self.row=None; self.free=0; self.trcd=trcd; self.trp=trp; self.tcl=tcl
    def request(self, row, arrival):
        start=max(arrival,self.free)
        hit=self.row==row
        delay=self.tcl+(0 if hit else self.trcd+(self.trp if self.row is not None else 0))
        self.row=row; self.free=start+delay
        return self.free,hit
