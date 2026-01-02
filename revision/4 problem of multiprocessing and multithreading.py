#problem 1: use two thread one thread prints even no. from 1-20 and thread odd no. 1-20
import threading

def even_num():
    for i in range(2, 21, 2):
        print("Even:" , i)

def odd_num():
    for i in range(1, 20, 2):
        print("Odd:", i)

t1 = threading.Thread(target=even_num)
t2 = threading.Thread(target=odd_num)

t1.start()
t2.start()

t1.join()
t2.join()
    
print("Done")

#problem 2: download_file(name) that use 3 thread to download file
import threading
import time

def download_file(name):
    print("Downlaoding student.txt")
    time.sleep(2)
    print("Download complete.")

files = ['file1', 'file2', 'file3']

start_time = time.time()

threads = [ ]

for file in files:
    t = threading.Thread(target=download_file, args= (file,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

end_time = time.time()

print("Total time:", end_time - start_time)

#problem 3: multiprocessing the sq of numbers from 1-10, each number processsed in sep process
# import multiprocessing

# def sq_num(n):
#     print(f"Number: {n}, Sqaure: {n*n}")

# if __name__ =="__main__":
#     processes = [ ]

#     for i in range(1, 11):
#         p = multiprocessing.process(target = sq_num, args= (i, ))
#         processes.append(p)
#         p.start()

#     for p in processes:
#             p.join()

#problem 4: calculate sum of sq from 1-10, use 4 process and calculate time
import multiprocessing
import time

def sum_of_square(start, end):
    total = 0
    for i in range(start, end):
        total += i*i
        return total
    
if __name__== "__main__":
    start_time = time.time

    pool = multiprocessing.pool(processes = 4)

    ranges = [ (1, 2_500_000), (2_500_000, 5_000_000), (5_000_000, 7_500_000), (7_500_000, 10_000_001)]

    results = pool.starmap(sum_of_square, ranges)
    pool.close()
    pool.join()

    total = sum(results)

    emd_time = time.time

print("Multiprocessing execution time: ", end_time - start_time)