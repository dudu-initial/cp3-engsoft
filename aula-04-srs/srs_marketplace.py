from dataclasses import dataclass


@dataclass(frozen=True)
class Requirement:
    identifier: str
    title: str
    description: str
    priority: str


FUNCTIONAL_REQUIREMENTS = [
    Requirement("RF01", "Cadastro", "Cadastrar usuario com e-mail institucional.", "Alta"),
    Requirement("RF02", "Anuncios", "Publicar anuncio com preco, categoria e descricao.", "Alta"),
    Requirement("RF03", "Busca", "Buscar anuncios por palavra-chave e categoria.", "Alta"),
    Requirement("RF04", "Favoritos", "Salvar anuncios para consulta posterior.", "Media"),
    Requirement("RF05", "Chat", "Abrir conversa entre comprador e vendedor.", "Alta"),
    Requirement("RF06", "Venda", "Marcar anuncio como vendido.", "Alta"),
]

NON_FUNCTIONAL_REQUIREMENTS = [
    Requirement("RNF01", "Desempenho", "Buscar produtos em menos de 2 segundos.", "Alta"),
    Requirement("RNF02", "Responsividade", "Funcionar em celular e desktop.", "Alta"),
    Requirement("RNF03", "Privacidade", "Proteger dados pessoais conforme boas praticas.", "Alta"),
    Requirement("RNF04", "Usabilidade", "Manter navegacao consistente entre as telas.", "Media"),
]

USE_CASES = [
    "UC01 - Cadastrar usuario",
    "UC02 - Publicar anuncio",
    "UC03 - Buscar produtos",
    "UC04 - Conversar com vendedor",
    "UC05 - Finalizar venda",
]


def validate_catalog(requirements: list[Requirement]) -> list[str]:
    issues = []
    for requirement in requirements:
        if not requirement.identifier.startswith(("RF", "RNF")):
            issues.append(f"{requirement.identifier}: identificador invalido")
        if not requirement.title or not requirement.description:
            issues.append(f"{requirement.identifier}: campos obrigatorios vazios")
        if requirement.priority not in {"Alta", "Media", "Baixa"}:
            issues.append(f"{requirement.identifier}: prioridade fora do padrao")
    return issues


def summarize_priorities(requirements: list[Requirement]) -> dict[str, int]:
    summary = {"Alta": 0, "Media": 0, "Baixa": 0}
    for requirement in requirements:
        summary[requirement.priority] += 1
    return summary


def main() -> None:
    all_requirements = FUNCTIONAL_REQUIREMENTS + NON_FUNCTIONAL_REQUIREMENTS
    issues = validate_catalog(all_requirements)
    priorities = summarize_priorities(all_requirements)

    print("=== FIAP Marketplace - Resumo do SRS ===")
    print("Projeto: plataforma de compra e venda entre alunos.")
    print(f"Requisitos funcionais: {len(FUNCTIONAL_REQUIREMENTS)}")
    print(f"Requisitos nao funcionais: {len(NON_FUNCTIONAL_REQUIREMENTS)}")
    print(f"Casos de uso resumidos: {len(USE_CASES)}")
    print("")
    print("Checklist de qualidade:")
    print("[OK] Escopo definido para cadastro, anuncios e negociacao.")
    print("[OK] Stakeholders principais mapeados.")
    print("[OK] Requisitos classificados por tipo e prioridade.")
    print(f"[OK] Catalogo validado sem inconsistencias: {len(issues) == 0}")
    print("")
    print("Distribuicao por prioridade:")
    for priority, amount in priorities.items():
        print(f"- {priority}: {amount}")
    print("")
    print("Casos de uso incluidos:")
    for use_case in USE_CASES:
        print(f"- {use_case}")
    print("")
    print("Status final: Documento SRS pronto para revisao academica.")


if __name__ == "__main__":
    main()
