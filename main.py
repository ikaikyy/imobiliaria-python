import csv
import sys

class Imovel:
    def __init__(self):
        self.valor_contrato = 2000.00
        self.aluguel_mensal_calculado = 0.0

    def get_contrato_parcelado(self, parcelas=5):
        return self.valor_contrato / parcelas

    def gerar_csv_orcamento(self):
        if self.aluguel_mensal_calculado == 0.0:
            print("Erro: O aluguel precisa ser calculado primeiro.")
            return

        nome_arquivo = 'orcamento_anual.csv'
        try:
            with open(nome_arquivo, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f, delimiter=';')
                writer.writerow(['Mes', 'Valor'])
                
                for i in range(1, 13):
                    writer.writerow([f'Mes {i}', f'R$ {self.aluguel_mensal_calculado:.2f}'])
            
            print(f"\n✅ Arquivo '{nome_arquivo}' gerado com sucesso!")

        except IOError as e:
            print(f"\n❌ Erro ao tentar escrever o arquivo CSV: {e}")
    
    def calcular_aluguel(self):
        raise NotImplementedError("Este método deve ser implementado pela subclasse.")

class Apartamento(Imovel):
    def __init__(self, num_quartos, tem_garagem, tem_criancas):
        super().__init__()
        self.num_quartos = num_quartos
        self.tem_garagem = tem_garagem
        self.tem_criancas = tem_criancas
        self.base_aluguel = 700.00

    def calcular_aluguel(self):
        valor = self.base_aluguel

        if self.num_quartos == 2:
            valor += 200.00
        
        if self.tem_garagem:
            valor += 300.00
        
        if not self.tem_criancas:
            valor *= 0.95

        self.aluguel_mensal_calculado = valor
        return valor

class Casa(Imovel):
    def __init__(self, num_quartos, tem_garagem):
        super().__init__()
        self.num_quartos = num_quartos
        self.tem_garagem = tem_garagem
        self.base_aluguel = 900.00

    def calcular_aluguel(self):
        valor = self.base_aluguel

        if self.num_quartos == 2:
            valor += 250.00
        
        if self.tem_garagem:
            valor += 300.00
        
        self.aluguel_mensal_calculado = valor
        return valor

class Estudio(Imovel):
    def __init__(self, incluir_vagas_base, vagas_extras):
        super().__init__()
        self.incluir_vagas_base = incluir_vagas_base
        self.vagas_extras = vagas_extras
        self.base_aluguel = 1200.00

    def calcular_aluguel(self):
        valor = self.base_aluguel

        if self.incluir_vagas_base:
            valor += 250.00
        
        valor += self.vagas_extras * 60.00
        
        self.aluguel_mensal_calculado = valor
        return valor

def perguntar_sim_nao(prompt):
    while True:
        resposta = input(f"{prompt} (s/n): ").strip().lower()
        if resposta == 's':
            return True
        elif resposta == 'n':
            return False
        else:
            print("Resposta inválida. Por favor, digite 's' (sim) ou 'n' (não).")

def perguntar_int_intervalo(prompt, opcoes):
    opcoes_str = "/".join(map(str, opcoes))
    while True:
        try:
            resposta = int(input(f"{prompt} ({opcoes_str}): ").strip())
            if resposta in opcoes:
                return resposta
            else:
                print(f"Opção inválida. Por favor, escolha uma das opções: {opcoes}")
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")

def main():
    print("===========================================")
    print("  Sistema de Orçamento - Imobiliária R.M   ")
    print("===========================================")

    print("Qual o tipo de imóvel para o orçamento?")
    print("  [1] Apartamento")
    print("  [2] Casa")
    print("  [3] Estudio")
    print("  [0] Sair")
    
    imovel = None

    while imovel is None:
        try:
            tipo = int(input("\nDigite a opção desejada: ").strip())

            if tipo == 1:
                print("\n--- Orçamento para Apartamento ---")
                quartos = perguntar_int_intervalo("Número de quartos?", [1, 2])
                garagem = perguntar_sim_nao("Incluir vaga de garagem?")
                criancas = perguntar_sim_nao("O morador possui crianças?")
                
                imovel = Apartamento(num_quartos=quartos, tem_garagem=garagem, tem_criancas=criancas)

            elif tipo == 2:
                print("\n--- Orçamento para Casa ---")
                quartos = perguntar_int_intervalo("Número de quartos?", [1, 2])
                garagem = perguntar_sim_nao("Incluir vaga de garagem?")
                
                imovel = Casa(num_quartos=quartos, tem_garagem=garagem)

            elif tipo == 3:
                print("\n--- Orçamento para Estudio ---")
                vagas_base = perguntar_sim_nao("Incluir o pacote de 2 vagas de estacionamento?")
                vagas_extras = 0
                if perguntar_sim_nao("Deseja incluir vagas extras?"):
                    vagas_extras = int(input("Quantas vagas extras? ").strip())
                
                imovel = Estudio(incluir_vagas_base=vagas_base, vagas_extras=vagas_extras)

            elif tipo == 0:
                print("Saindo do sistema...")
                sys.exit()
                
            else:
                print("Opção inválida. Tente novamente.")

        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")
        
    valor_aluguel = imovel.calcular_aluguel()
    valor_contrato_parcelado = imovel.get_contrato_parcelado()

    print("\n===========================================")
    print("           ORÇAMENTO GERADO                ")
    print("-------------------------------------------")
    print(f"  Aluguel Mensal: R$ {valor_aluguel:.2f}")
    print("-------------------------------------------")
    print(f"  Valor do Contrato: R$ {imovel.valor_contrato:.2f}")
    print(f"  (pode ser parcelado em 5x de R$ {valor_contrato_parcelado:.2f})")
    print("===========================================")

    if perguntar_sim_nao("\nDeseja gerar um arquivo .csv com as 12 parcelas?"):
        imovel.gerar_csv_orcamento()

    print("\nObrigado por usar o sistema da Imobiliária R.M!")


if __name__ == "__main__":
    main()
