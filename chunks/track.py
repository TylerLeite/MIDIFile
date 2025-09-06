'''
Created on 15 Sep 2019

@author: julianporter
'''

from .chunk import Chunk
from MIDI.Events import MetaEvent, MIDIEvent, SysExEvent
import traceback


class Track(Chunk):

    def __init__(self,header,length,data,containsTiming = True):
        super().__init__(header,length,data)
        self.events=[]
        self.containsTiming = containsTiming

    def parse(self):
        self.buffer=self.data
        time=0 if self.containsTiming else None
        delta=0 if self.containsTiming else None
        # self.buffer=self.buffer[8:]
        print_next = False
        try:
            while len(self.buffer)>0 :
                if self.containsTiming:
                    delta, _=self.getVarLengthInt()
                    time+=delta
                eventType=self.buffer[0]
                if eventType == 0xff:     # Meta event
                    event = MetaEvent(delta,time,self.buffer)
                elif eventType in [0xf0, 0xf7]: # SysEx event
                    event = SysExEvent(delta,time,self.buffer)
                    print_next = True
                else:
                    event = MIDIEvent(delta,time,self.buffer)
                length = len(event)

                self.events.append(event)
                self.buffer=self.buffer[length:]
        except Exception:
            traceback.print_exc()
            pass

    def __iter__(self):
        return iter(self.events)

    def __len__(self):
        return len(self.events)

    def __getitem__(self,index):
        return self.events[index]

    def __str__(self):
        return self.stringify(self.events, '\n')

