# from dataclasses import dataclass
import BstMap_easystring as bst

# Program starts
# Add pairs
d = {"Ella": 39, "Owen": 40, "Fred": 44, "Zoe": 41, "Adam": 27, "Ceve": 37,}  # "Freda": 55, "Zoea": 54, "Adama": 56, "Cevea": 57}
map = bst.BstMap()
for k, v in d.items():
    map.put(k, v)
print(map.to_string())        # { (Adam,27) (Ceve,37) (Ella,39) (Fred,44) (Owen,40) (Zoe,41) }
