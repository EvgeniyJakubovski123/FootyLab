class Player:
    def __init__(
        self,
        name: str,
        position: str,
        height: int,
        nationality: str,
        age: int,
        club: str | None = None,
    ):
        if name.strip() == "":
            raise ValueError("Name cannot be empty")
        if position.strip() == "":
            raise ValueError("Position cannot be empty")
        if height <= 0:
            raise ValueError("Height cannot be zero or negative")
        if nationality.strip() == "":
            raise ValueError("Nationality cannot be empty")
        if age <= 0:
            raise ValueError("Age cannot be zero or negative")
        self._name = name.strip()
        self._position = position.strip()
        self._height = height
        self._nationality = nationality.strip()
        self._age = age
        self._club = club.strip() if club else None
