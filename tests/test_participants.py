from lib.participants import participants

def test_no_participants():
  assert participants([]) == ""