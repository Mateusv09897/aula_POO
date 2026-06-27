# 1. Classe Pai (Classe Base)
class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

    def trabalhar(self):
        return f"{self.nome} está trabalhando."

# 2. Classe Filha (Herança)
class Desenvolvedor(Funcionario):
    # O Desenvolvedor herda 'nome' e 'salario' automaticamente
    def codar(self):
        return f"{self.nome} está codando um sistema."

# 3. Testando a Herança
dev = Desenvolvedor("Mateus", 5000)
print(dev.trabalhar()) # Herdado do Pai
print(dev.codar())     # Específico do Filho