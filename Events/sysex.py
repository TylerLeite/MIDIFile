from .event import Event

class SysExEvent(Event):
    
  
    def __init__(self,delta,time,buffer):
        super().__init__(delta,time,buffer)
        length, n=self.getVarLengthInt()
        self.data=self.getChunk(length-1)
        self.length = n+len(self.data)+2
        
    def __str__(self):
        return f'SysEx@{self.time} ({self.header}) [{self.data.hex()}]'

    def to_bytes(self):
        b = bytearray()
        if self.delta is not None:
            delta = self.getVarLengthBytes(self.delta)
            b.extend(delta)
        b.extend(self.header.to_bytes(1, "big"))
        length_bytes = self.getVarLengthBytes(len(self.data)+1) # include 0xf7 appended to end
        b.extend(length_bytes)
        b.extend(self.data)
        b.extend([0xf7])

        return b