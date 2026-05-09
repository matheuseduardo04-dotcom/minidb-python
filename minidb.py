import os
import struct


MAGIC = b"MINIDB01"


class Database:
    def __init__(self, arquivo="dados.db"):
        self.arquivo = arquivo
        self.dados = {}
        self._dirty = False
        self._carregar()

    def _carregar(self):
        if not os.path.exists(self.arquivo):
            self.dados = {}
            self._dirty = False
            return

        with open(self.arquivo, "rb") as f:
            magic = f.read(8)
            if magic != MAGIC:
                self.dados = {}
                self._dirty = False
                return

            (count,) = struct.unpack(">I", f.read(4))
            self.dados = {}
            for _ in range(count):
                (klen,) = struct.unpack(">H", f.read(2))
                chave = f.read(klen).decode("utf-8")
                (vlen,) = struct.unpack(">I", f.read(4))
                valor = f.read(vlen).decode("utf-8")
                self.dados[chave] = valor

        self._dirty = False

    def save(self):
        with open(self.arquivo, "wb") as f:
            f.write(MAGIC)
            f.write(struct.pack(">I", len(self.dados)))
            for chave, valor in self.dados.items():
                chave_bytes = chave.encode("utf-8")
                valor_bytes = str(valor).encode("utf-8")
                f.write(struct.pack(">H", len(chave_bytes)))
                f.write(chave_bytes)
                f.write(struct.pack(">I", len(valor_bytes)))
                f.write(valor_bytes)
        self._dirty = False

    def discard(self):
        self._carregar()

    @property
    def dirty(self):
        return self._dirty

    def set(self, chave, valor):
        self.dados[chave] = valor
        self._dirty = True

    def get(self, chave):
        return self.dados.get(chave)

    def delete(self, chave):
        if chave in self.dados:
            del self.dados[chave]
            self._dirty = True
            return True
        return False

    def list_all(self):
        return list(self.dados.items())

    def clear(self):
        if self.dados:
            self.dados = {}
            self._dirty = True

    def __len__(self):
        return len(self.dados)
