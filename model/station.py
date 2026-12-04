from dataclasses import dataclass

@dataclass
class Station:
   station_id : int
   name : str

   def __str__(self):
       return f"{self.name} ({self.station_id})"

   def __hash__(self):
       return hash(self.station_id)

   def __lt__(self, other):
       return self.station_id < other.station_id