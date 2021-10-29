
import numpy

#data = [(1, 57308), (2, 308057), (3, 382827), (4, 337384)]
data = numpy.random.random(50)
print(data)
bins = numpy.linspace(0, 1, 10)

digitized = numpy.digitize(data, bins)
bin_means = [data[digitized == i].mean() for i in range(1, len(bins))]
print(bin_means)

#bin_means = (numpy.histogram(data, bins, weights=data)[0] / numpy.histogram(data, bins)[0])
