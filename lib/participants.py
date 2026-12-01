def participants(names):
  if names == []:
    return ""
  elif len(names) == 1:
    return names[0]
  if len(names) == 2:
    return " & ".join(names) 
  if len(names) >= 3:
    return ", ".join(names[:-1]) + " & " + names[-1]
   
