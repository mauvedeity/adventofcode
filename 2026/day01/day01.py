#!env python3
#
from collections import Counter

def process_a(inputfile):
  ids = []
  with open(inputfile, 'rt') as inf:
    for l in inf:
      ids.append(int(l))
  kount = Counter(ids)
  one = (kount.most_common()[0][0])
  two = (kount.most_common()[1][0])
  thr = (kount.most_common()[2][0])
  return(one * two * thr)

def process_b(inputfile):
  ids = []
  with open(inputfile,'rt') as inf:
    for l in inf:
      ids.append(int(l))
  kount = Counter(ids)
  one = (kount.most_common()[-1][0])
  two = (kount.most_common()[-2][0])
  thr = (kount.most_common()[-3][0])
  return(one * two * thr)

def process():
  print('Part 1: ', process_a('input.txt'))
  print('Part 2: ', process_b('input.txt'))

if __name__ == "__main__":
    process()
