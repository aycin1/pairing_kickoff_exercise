def participants(names):
  if names == []:
    return ""
  elif len(names) == 1:
    return names[0]
  if len(names) == 2:
    return names[0] + " & " + names[1]
  if len(names) >= 3:
    last_2 = names[-2]+ " & " + names[-1]
    first_names = names[0:-2]
    joined_names = ", ".join(first_names)
    return joined_names + ", " + last_2
  