#!env python3
#
fielddesc = 'roygbv'
from collections import Counter
#
def way_point_distance(curr: str, new:str) -> int:
  moves = 0
  if(fielddesc.find(new) != -1):
    moves = fielddesc.find(new) - fielddesc.find(curr)
    if (moves <= 0):
      moves += 6
  return(moves)

def process_a(inputfile: str) -> int:
  with open(inputfile,'rt') as inf:
    program = inf.readline()
  program = program.strip()
  pos = 'r'
  moves = 0
  for c in program:
    moves += way_point_distance(pos, c)
    pos = c
  return(moves)

def transform_program(program: str) -> str:
  kount = Counter(program)
  rct = kount['r']
  oct = kount['o']
  yct = kount['y']
  gct = kount['g']
  bct = kount['b']
  vct = kount['v']
  program = ('r' * rct) + ('v' * vct) + ('b' * bct) + ('g' * gct) + ('y' * yct) + ('o' * oct)
  return(program)

def process_b(inputfile: str) -> int:
  with open(inputfile,'rt') as inf:
    program = inf.readline()
  program = program.strip()
  program = transform_program(program)
  pos = 'r'
  moves = 0
  for c in program:
    moves += way_point_distance(pos, c)
    pos = c
  return(moves)

def process():
  print("Part 1:", process_a('input.txt'))
  print("Part 2:", process_b('input.txt'))

if __name__ == "__main__":
    process()
