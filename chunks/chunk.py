'''
Created on 15 Sep 2019

@author: julianporter
'''
from MIDI.base import Base

class Chunk(Base):
    
    def __init__(self,header=b'',length=b'',data=b''):
        super().__init__()
        self.header_bytes=header
        self.length_bytes=length
        self.data=data
        
    def __len__(self):
        return len(self.data)
    
    def __str__(self):
        return self.stringify(self.data)
