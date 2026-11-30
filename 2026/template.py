#!env python3

def process_a(inputfile):
  with open(inputfile,'rt') as inf:
    pass
  return(0)

def process_b(inputfile):
  with open(inputfile,'rt') as inf:
    pass
  return(0)

def process():
  print(process_a('input.txt'))
  print(process_b('input.txt'))

if __name__ == "__main__":
    process()
