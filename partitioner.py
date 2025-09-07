'''
Created on 14 Sep 2019

@author: julianporter
'''

import MIDI.chunks
from MIDI.base import Base

class MIDIFile(object):

    def __init__(self,filename):
        with open(filename,mode='rb') as file:
            self.bytes=file.read()
        self.header=None
        self.tracks=[]
        self.other_data={}

    def parse(self):
        buffer=self.bytes
        while len(buffer)>8:
            header=buffer[0:4].decode()
            length=Base.build(buffer[4:8])
            if header=='MThd' : # header
                if length != 6:
                    raise Exception('Header chunk must have length 6')
                self.header = MIDI.chunks.Header(buffer[0:4],buffer[4:8],buffer[8:8+length])

            elif header=='MTrk' : # track
                self.tracks.append(MIDI.chunks.Track(buffer[0:4],buffer[4:8],buffer[8:8+length]))
            else:
                print(f'Unknown chunk type {header} - skipping')
            buffer = buffer[8+length:]

    def export(self, ofilen):
        # export from python objects, not byte array
        b = bytearray()

        # add header
        b.extend(self.header.to_bytes())


        for track in self.tracks:
            b.extend(track.header_bytes)
           
            track_length = 0
            events_bytes = bytearray()
            # TODO: calculate new track length
            for event in track:
                byts = event.to_bytes()
                track_length += len(byts)
                events_bytes.extend(byts)
            
            track_length_bytes = track_length.to_bytes(4, "big")
            b.extend(track_length_bytes)
            b.extend(events_bytes)

        with open(ofilen, "wb") as ofile:
            ofile.write(b)

    def __str__(self):
        out=[]
        if self.header:
            out.append("Header:")
            out.append(str(self.header))
        else:
            out.append('No header!')
        for idx, track in enumerate(self):
            out.append(f'\tTrack {idx} of length {len(track)}')
        return '\n'.join(out)

    def __iter__(self):
        return iter(self.tracks)

    def __len__(self):
        return len(self.tracks)

    def __getitem__(self,index):
        return self.tracks[index]

    @property
    def format(self):
        return self.header.format

    @property
    def division(self):
        return self.header.division









