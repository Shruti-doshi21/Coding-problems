#problem 1: find mean
import statistics

data = [ 2, 4, 6, 8]
s = statistics.mean(data)
print(s)

#problem 2: median
import statistics

data = [ 3, 7, 5, 9, 11]
s = statistics.median(data)
print(s)

#problem 3:mode
import statistics

data = [1, 2, 2, 3, 4, 4, 4, 5 ]
s = statistics.mode(data)
print(s)

#problem 4: variance
import statistics

data = [ 2, 4, 6]
s = statistics.variance(data)
print(s)

#problem 5: standard deviation
import statistics

data = [ 1, 3, 5]
s = statistics.stdev(data)
print(s)
