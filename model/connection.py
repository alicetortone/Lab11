from dataclasses import dataclass
from model.station import Station

@dataclass
class Connection:
    connection_id : str
    s1 : Station
    s2 : Station
    anno : int

    def __str__(self):
        return f'{self.connection_id} : {self.s1} - {self.s2}, anno {self.anno}'