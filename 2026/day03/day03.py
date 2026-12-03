#!env python3

def check_pts(field, i: int, j: int, k:int) -> int:
  c1 = ''
  rv = 0
  c1 += field[i][j]
  c1 += field[i+k][j]
  c1 += field[i][j+k]
  c1 += field[i+k][j+k]
  if(c1 == '####'):
    rv = 1
  return(rv)

def process_a(inputfile):
  sq_kount = 0
  field = []
  with open(inputfile,'rt') as inf:
    for l in inf:
      field.append(l.strip())
  max_wide = len(field[0])
  max_high = len(field)

  for k in range(1, max_wide):
    for i in range(0, max_high - k):
      for j in range(0, max_wide - k):
        sq_kount += check_pts(field, i, j, k)

  return(sq_kount)

def process_b(inputfile):
  sq_kount = 0
  with open(inputfile,'rt') as inf:
    pass
  return(sq_kount)

def process():
  print(process_a('input.txt'))
  print(process_b('input.txt'))

if __name__ == "__main__":
    process()
