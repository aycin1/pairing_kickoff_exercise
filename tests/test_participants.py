from lib.participants import participants

def test_no_participants():
  assert participants([]) == ""

def test_one_item_in_list_returns_name():
  assert participants(["Bart"]) == "Bart"

def test_two_participants_returns_two_items_in_list():
  assert participants(["Bart", "Lisa"]) == "Bart & Lisa"

def test_three_items_returns_names_correctly():
  assert participants(["Bart", "Lisa", "Maggie"]) == "Bart, Lisa & Maggie"

def test_four_items_returns_names_correctly():
  assert participants(["Bart", "Lisa", "Maggie", "Marge"]) == "Bart, Lisa, Maggie & Marge"
