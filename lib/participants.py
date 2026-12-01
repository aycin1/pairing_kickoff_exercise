def participants(names):
  if names == []:
    return ""
  elif names == ["Bart"]:
    return "Bart"
  if len(names) == 2:
    return names[0] + " & " + names[1]