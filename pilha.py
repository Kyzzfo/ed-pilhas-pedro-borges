class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.topo = None
        self._size = 0

    def push(self, data):
        new_node = Node(data)       
        new_node.next = self.topo   
        self.topo = new_node        
        self._size = self._size + 1

    def pop(self):
        if self.topo is None:
            return None
        removed = self.topo
        self.topo = self.topo.next
        self._size = self._size - 1
        return removed.data

    def __len__(self):
        return self._size

class SolucoesPilha:
    @staticmethod
    def inverter_string(palavra):
        pilha = Stack()
        for letra in palavra:
            pilha.push(letra)
        
        resultado = ""
        while len(pilha) > 0:
            resultado += pilha.pop()
        return resultado

    @staticmethod
    def verificar_parenteses(expressao):
        pilha = Stack()
        for char in expressao:
            if char == '(':
                pilha.push('(')
            elif char == ')':
                if len(pilha) == 0:
                    return "Inválido"
                pilha.pop()
        
        return "Válido" if len(pilha) == 0 else "Inválido"

print("--- EXERCÍCIO 1 ---")
entrada = "ALGORITMO"
print(f"Entrada: {entrada}")
print(f"Saída: {SolucoesPilha.inverter_string(entrada)}")

print("\n--- EXERCÍCIO 2 ---")
testes = ["((A+B) * C)", "(A+B))", "((A+B)"]
for t in testes:
    print(f"{t}: {SolucoesPilha.verificar_parenteses(t)}")
