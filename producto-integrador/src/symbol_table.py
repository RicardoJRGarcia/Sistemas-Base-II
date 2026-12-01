from dataclasses import dataclass


@dataclass
class Symbol:
    name: str
    data_type: str      # "int", "float", "str"
    pic_raw: str
    size: int
    line: int


class SymbolTable:
    def __init__(self):
        self._symbols: dict[str, Symbol] = {}

    def declare(self, symbol: Symbol) -> bool:
        key = symbol.name.upper()
        if key in self._symbols:
            return False
        self._symbols[key] = symbol
        return True

    def lookup(self, name: str) -> Symbol | None:
        return self._symbols.get(name.upper())