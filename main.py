# CLI principal para cadastrar perfis e gerar recomendações
from models import Perfil, Competencia, CareerRecommender
import database as db

def input_int(prompt, default=None):
    try:
        s = input(prompt)
        if s.strip() == "" and default is not None:
            return default
        return int(s)
    except Exception:
        print("Entrada inválida — usando 0")
        return 0

def cadastrar_perfil():
    nome = input("Nome do profissional: ").strip()
    descricao = input("Descrição breve (opcional): ").strip()
    perfil = Perfil(nome, [], descricao)
    print("Agora informe competências (digite 'fim' para encerrar):")
    while True:
        comp = input("Nome da competência: ").strip()
        if comp.lower() == 'fim':
            break
        nivel = input_int("Nível (0-100): ", default=0)
        perfil.add_competencia(comp, nivel)
    db.append_profile(perfil)
    print("Perfil salvo com sucesso!\n")
    return perfil

def listar_perfis():
    profiles = db.load_profiles()
    if not profiles:
        print("Nenhum perfil cadastrado.")
        return []
    for i,p in enumerate(profiles):
        print(f"[{i}] {p.nome} - {p.descricao}")
    return profiles

def mostrar_recomendacoes_para_perfil(perfil):
    recommender = CareerRecommender()
    recs = recommender.recommend(perfil, top_n=3)
    print(f"\nRecomendações para {perfil.nome}:")
    for r in recs:
        print(f"- {r['carreira']} (score {r['score']})")
        print("  Trilhas sugeridas:")
        for s in r['sugestoes']:
            print(f"    * {s}")
    print("")

def carregar_e_selecionar():
    profiles = db.load_profiles()
    if not profiles:
        print("Nenhum perfil salvo. Cadastre um primeiro.")
        return None
    for i,p in enumerate(profiles):
        print(f"[{i}] {p.nome}")
    idx = input_int("Escolha o índice do perfil: ")
    if 0 <= idx < len(profiles):
        return profiles[idx]
    print("Índice inválido.")
    return None

def main_menu():
    while True:
        print("--- Future Skills Lab — CLI ---")
        print("1. Cadastrar perfil")
        print("2. Listar perfis")
        print("3. Gerar recomendações para um perfil salvo")
        print("4. Testes demo (cria 3 perfis de exemplo)")
        print("0. Sair")
        opt = input("Opção: ").strip()
        if opt == '1':
            cadastrar_perfil()
        elif opt == '2':
            listar_perfis()
        elif opt == '3':
            perfil = carregar_e_selecionar()
            if perfil:
                mostrar_recomendacoes_para_perfil(perfil)
        elif opt == '4':
            demo()
        elif opt == '0':
            print("Tchau!")
            break
        else:
            print("Opção inválida.")


def demo():
    p1 = Perfil('Ana Silva', [Competencia('lógica',80), Competencia('programação',75), Competencia('estatística',60)], 'Interesse em dados')
    p2 = Perfil('Bruno Souza', [Competencia('programação',90), Competencia('estrutura de dados',85), Competencia('algoritmos',80)], 'Dev iniciante avançando')
    p3 = Perfil('Carla Lima', [Competencia('criatividade',90), Competencia('design',80), Competencia('empatia',70)], 'Interesse em design e UX')
    from database import save_profiles
    save_profiles([p1,p2,p3])
    print("Perfis de demo criados (3). Use 'Listar perfis' para ver.")


if __name__ == '__main__':
    main_menu()