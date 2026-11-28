import struct
import io

class File:
    def __init__(self, filename: str = None, mode: str = "rb", data: bytes = None):
        if data is not None:
            self.f = io.BytesIO(data)
            self.is_memory = True
        else:
            self.f = open(filename, mode)
            self.is_memory = False
        self.mode = mode

    def valid(self) -> bool:
        return self.f is not None

    def close(self):
        if self.f:
            self.f.close()

    def read(self, size: int) -> bytes:
        return self.f.read(size)

    def write(self, data: bytes):
        self.f.write(data)

    def get_current_address(self) -> int:
        return self.f.tell()

    def go_to_address(self, address: int):
        self.f.seek(address)

    def go_to_end(self):
        self.f.seek(0, io.SEEK_END)

    def get_file_size(self) -> int:
        current = self.f.tell()
        self.f.seek(0, io.SEEK_END)
        size = self.f.tell()
        self.f.seek(current)
        return size

    # Read Helpers
    
    def read_header(self, signature: str) -> bool:
        sig = self.read(len(signature))
        return sig.decode('ascii', errors='ignore') == signature

    def read_int16_le(self) -> int:
        return struct.unpack('<H', self.read(2))[0]

    def read_int32_le(self) -> int:
        return struct.unpack('<I', self.read(4))[0]

    def read_uchar(self) -> int:
        return struct.unpack('<B', self.read(1))[0]

    def read_string(self) -> str:
        chars = []
        while True:
            char = self.read(1)
            if not char or char == b'\x00':
                break
            chars.append(char)
        return b''.join(chars).decode('utf-8', errors='ignore')

    # Write Helpers
    
    def write_header(self, signature: str, big_endian: bool = False):
        self.write(signature.encode('ascii'))

    def write_int16_le(self, value: int):
        self.write(struct.pack('<H', value))

    def write_int32_le(self, value: int):
        self.write(struct.pack('<I', value))

    def write_uchar(self, value: int):
        self.write(struct.pack('<B', value))

    def write_null(self, size: int):
        self.write(b'\x00' * size)

    def write_string(self, string: str):
        self.write(string.encode('utf-8') + b'\x00')

    # Utilities

    def fix_padding(self, alignment: int = 0x40):
        current = self.get_current_address()
        padding = (alignment - (current % alignment)) % alignment
        if padding > 0:
            self.write_null(padding)
            
    def flush(self):
        self.f.flush()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()