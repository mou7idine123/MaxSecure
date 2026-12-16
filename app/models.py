from flask_login import UserMixin


class User(UserMixin):

    def __init__(
        self,
        id,
        username,
        email,
        role,
        is_active
    ):
        self.id = id
        self.username = username
        self.email = email
        self.role = role
        self._is_active = is_active

    @property
    def is_active(self):
        return self._is_active

    @property
    def is_admin(self):
        return self.role == "admin"

    def get_id(self):
        return str(self.id)
