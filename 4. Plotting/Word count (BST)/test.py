import pandas as pd

#df = pd.read_csv(r"C:\Users\lillo\Desktop\TEST_PANDAS.xlsx")

lst = [(1, 57308), (2, 308057), (3, 382827), (4, 337384)]
lst_2 = 1, 2, 3, 4, 5, 6, 7, 8
bins = [0, 2, 4, 6]


def splitIntoBins2(arr, bins):
    binends = bins[1:]
    binstarts = bins[:-1]
    allbins = [[] for _ in binends] # Pre-make a list-of-lists to hold values

    for elem in arr:
        for i, (lower_bound, upper_bound) in enumerate(zip(binstarts, binends)):
            if upper_bound >= elem[0] and lower_bound <= elem[0]:
                allbins[i].append(elem) # Add this element to the bin
                break
    return allbins


splitIntoBins2(lst, bins)
print(splitIntoBins2(lst, bins))

#lst["group"] = pd.cut(lst[""])
