from unittest.mock import Mock
from return_values import UserService

def test_get_username():
    db = Mock()
    db.find_user.return_value = "Alice"

    service = UserService(db)

    assert service.get_username(1) == "Alice"

def test_multiple_return_values():
    mock = Mock()
    mock.next_id.side_effect = [1, 2, 3]

    assert mock.next_id() == 1
    assert mock.next_id() == 2
    assert mock.next_id() == 3