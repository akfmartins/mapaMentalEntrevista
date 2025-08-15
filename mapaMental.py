import matplotlib.pyplot as plt
import networkx as nx

# Criar o grafo
G = nx.DiGraph()

# Nós principais
G.add_node("Perguntas Estratégicas", color="lightblue")
G.add_node("Produto & Operação", color="lightgreen")
G.add_node("Métricas & Performance", color="lightgreen")
G.add_node("Cliente & Experiência", color="lightgreen")
G.add_node("Equipe & Gestão", color="lightgreen")
G.add_node("Visão Estratégica", color="lightgreen")

# Conectar nós principais
G.add_edges_from([
    ("Perguntas Estratégicas", "Produto & Operação"),
    ("Perguntas Estratégicas", "Métricas & Performance"),
    ("Perguntas Estratégicas", "Cliente & Experiência"),
    ("Perguntas Estratégicas", "Equipe & Gestão"),
    ("Perguntas Estratégicas", "Visão Estratégica")
])

# Sub-nós com respostas
sub_nodes = {
    "Produto & Operação": [
        ("Quais desafios técnicos no suporte via API?", "Mostre experiência com troubleshooting de integrações e APIs"),
        ("Como lidam com incidentes críticos?", "Cite método que já usou para comunicação rápida com clientes")
    ],
    "Métricas & Performance": [
        ("Quais KPIs são prioridade?", "Explique como já melhorou SLA, NPS ou FCR"),
        ("Benchmark de tempo de resposta?", "Mostre caso real de redução no tempo médio de atendimento")
    ],
    "Cliente & Experiência": [
        ("Integração com Produto?", "Fale sobre experiência convertendo feedback em melhorias"),
        ("Processo de pós-atendimento?", "Comente como evitou reincidência de tickets")
    ],
    "Equipe & Gestão": [
        ("Perfil do time de suporte?", "Mostre como treinou ou estruturou equipes"),
        ("Capacitação em segurança e LGPD?", "Fale de experiência com compliance e dados sensíveis")
    ],
    "Visão Estratégica": [
        ("Suporte como diferencial competitivo?", "Explique como atendimento proativo reteve clientes"),
        ("Planos para suporte preventivo?", "Mostre como implantou monitoramento proativo")
    ]
}

# Adicionar sub-nós e conexões
for main_node, qa_pairs in sub_nodes.items():
    for q, a in qa_pairs:
        G.add_node(q, color="lightyellow")
        G.add_node(a, color="lightpink")
        G.add_edge(main_node, q)
        G.add_edge(q, a)

# Definir cores
colors = [G.nodes[n].get("color", "white") for n in G.nodes]

# Layout
pos = nx.spring_layout(G, k=0.6, seed=42)

# Plotar
plt.figure(figsize=(16, 10))
nx.draw(G, pos, with_labels=True, node_size=2500, node_color=colors,
        font_size=8, font_weight="bold", edge_color="gray", arrows=True)
plt.title("Mapa Mental – Perguntas Estratégicas + Possíveis Respostas", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.show()
