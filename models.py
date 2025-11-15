# Modelos do sistema: Perfil, Competencia e Recomendador de Carreiras

from typing import List, Dict

class Competencia:
    def __init__(self, nome: str, nivel: int):
        self.nome = nome
        self.nivel = max(0, min(100, nivel))  # 0..100

    def to_dict(self):
        return {"nome": self.nome, "nivel": self.nivel}

    @staticmethod
    def from_dict(d):
        return Competencia(d["nome"], d["nivel"])

class Perfil:
    def __init__(self, nome: str, competencias: List[Competencia]=None, descricao: str=""):
        self.nome = nome
        self.competencias = competencias or []
        self.descricao = descricao

    def add_competencia(self, nome: str, nivel: int):
        self.competencias.append(Competencia(nome, nivel))

    def to_dict(self):
        return {
            "nome": self.nome,
            "descricao": self.descricao,
            "competencias": [c.to_dict() for c in self.competencias]
        }

    @staticmethod
    def from_dict(d):
        comp = [Competencia.from_dict(c) for c in d.get("competencias", [])]
        return Perfil(d["nome"], comp, d.get("descricao",""))

class CareerRecommender:
    """Algoritmo simples que mapeia competências para carreiras e sugere trilhas."""
    # um mapeamento exemplo: carreira -> competências relevantes
    CAREER_MAP = {
        "Data Scientist": ["lógica", "estatística", "programação", "machine learning", "análise de dados"],
        "Engenharia de Software": ["programação", "estrutura de dados", "algoritmos", "design de software"],
        "UX/UI Designer": ["criatividade", "design", "colaboração", "empatia"],
        "Product Manager": ["colaboração", "comunicação", "gestão", "visão de produto"],
        "Cybersecurity Specialist": ["segurança", "redes", "cripto", "pensamento crítico"],
        "Cloud Engineer": ["cloud", "infraestrutura", "devops", "programação"],
        "AI Engineer": ["machine learning", "programação", "matemática", "modelagem"],
    }

    def __init__(self):
        pass

    def score_profile_for_career(self, perfil: Perfil) -> Dict[str, float]:
        """Retorna um score (0-100) estimado para cada carreira com base nas competências do perfil."""
        scores = {}
        comp_map = {c.nome.lower(): c.nivel for c in perfil.competencias}
        for career, comps in self.CAREER_MAP.items():
            total = 0
            count = 0
            for comp in comps:
                count += 1
                total += comp_map.get(comp.lower(), 0)
            if count > 0:
                scores[career] = total / count
            else:
                scores[career] = 0.0
        return scores

    def recommend(self, perfil: Perfil, top_n: int = 3):
        scores = self.score_profile_for_career(perfil)
        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        recommendations = []
        for career, score in ranked[:top_n]:
            recommendations.append({
                "carreira": career,
                "score": round(score,1),
                "sugestoes": self.suggest_learning_paths(career, perfil)
            })
        return recommendations

    def suggest_learning_paths(self, career: str, perfil: Perfil):
        # sugestões simples com base na carreira
        suggestions = {
            "Data Scientist": ["Curso de Estatística", "Python para Data Science", "Projetos com pandas e scikit-learn"],
            "Engenharia de Software": ["Estruturas de Dados e Algoritmos", "Padrões de Projeto", "Projetos backend/frontend"],
            "UX/UI Designer": ["Design de Interfaces", "Ferramentas Figma/Adobe XD", "Testes com usuários"],
            "Product Manager": ["Gestão de Produtos", "Comunicação e Stakeholders", "Metodologias Ágeis"],
            "Cybersecurity Specialist": ["Fundamentos de Segurança", "Redes e Firewalls", "CTFs e práticas"],
            "Cloud Engineer": ["Conceitos de Cloud (AWS/Azure/GCP)", "Containers e Kubernetes", "Infra as Code"],
            "AI Engineer": ["Machine Learning avançado", "Deploy de Modelos", "Matemática para ML"],
        }
        return suggestions.get(career, ["Aprimorar competências base"])