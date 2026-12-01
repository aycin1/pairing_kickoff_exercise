def participants(names):
  if names == []:
    return ""
  elif len(names) == 1:
    return names[0]
  if len(names) == 2:
    return names[0] + " & " + names[1]
  if len(names) == 3:
    return names[0] + ", " + names[1] + " & " + names[2]
  if len(names) == 4:
      return names[0] + ", " + names[1] + ", " + names[2] + " & " + names[3]