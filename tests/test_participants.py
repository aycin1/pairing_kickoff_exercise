from lib.participants import participants

def test_no_participants():
  assert participants([]) == ""

def test_one_item_in_list_returns_name():
  assert participants(["Bart"]) == "Bart"