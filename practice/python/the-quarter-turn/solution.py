def rotate_90_clockwise(matrix: list) -> list:
  
  reversed = matrix[::-1]
  outer = []
  for i in range(len(reversed)):
    inner = []
    for row in reversed:
      inner.append(row[i])
    outer.append(inner)
  
  return outer
