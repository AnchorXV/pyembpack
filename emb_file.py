import os
from binary import File
from utils import name_from_filename

class EMBFile:
    def __init__(self, data: bytes = b"", name: str = "", index: int = 0):
        self.data = data
        self.name = name
        self.index = index

    @classmethod
    def from_filename(cls, filename: str) -> "EMBFile":
        if not os.path.exists(filename):
            raise FileNotFoundError(f"File not found: {filename}")
            
        with open(filename, "rb") as f:
            data = f.read()

        name = name_from_filename(filename)
        return cls(data=data, name=name, index=0)

    def get_data(self) -> bytes:
        return self.data

    def get_size(self) -> int:
        return len(self.data)

    def set_name(self, name: str):
        self.name = name

    def get_name(self) -> str:
        return self.name

    def set_index(self, index: int):
        self.index = index

    def get_index(self) -> int:
        return self.index

    def write(self, file_obj: File):
        file_obj.write(self.data)

    def save(self, filename: str):
        if not self.data:
            return
        with open(filename, "wb") as f:
            f.write(self.data)

    def clone(self) -> "EMBFile":
        return EMBFile(data=self.data, name=self.name, index=self.index)