from dataclasses import dataclass


@dataclass
class SolicitacaoCadastro:
    nome: str
    email: str
    cpf: str
    senha: str
    status: str = "EM_ANALISE"


class ValidadorCadastro:
    @staticmethod
    def validar_email(email: str) -> bool:
        return email.endswith("@fiap.com.br") or email.endswith("@aluno.fiap.com.br")

    @staticmethod
    def validar_cpf(cpf: str) -> bool:
        return cpf.isdigit() and len(cpf) == 11

    @staticmethod
    def validar_senha(senha: str) -> bool:
        return len(senha) >= 8 and any(char.isdigit() for char in senha)

    def analisar(self, solicitacao: SolicitacaoCadastro) -> list[str]:
        pendencias = []
        if not self.validar_email(solicitacao.email):
            pendencias.append("email fora do dominio permitido")
        if not self.validar_cpf(solicitacao.cpf):
            pendencias.append("cpf invalido")
        if not self.validar_senha(solicitacao.senha):
            pendencias.append("senha fraca")
        return pendencias


class ModeradorCadastro:
    def decidir(self, solicitacao: SolicitacaoCadastro, pendencias: list[str]) -> str:
        if pendencias:
            solicitacao.status = "REPROVADO"
            return f"Solicitacao de {solicitacao.nome} reprovada: {', '.join(pendencias)}."
        solicitacao.status = "APROVADO"
        return f"Solicitacao de {solicitacao.nome} aprovada e conta liberada."


def processar_fluxo(solicitacao: SolicitacaoCadastro) -> list[str]:
    validador = ValidadorCadastro()
    moderador = ModeradorCadastro()

    eventos = [
        f"Usuario envia cadastro: {solicitacao.nome}",
        "Sistema valida e-mail, CPF e senha.",
    ]

    pendencias = validador.analisar(solicitacao)
    if pendencias:
        eventos.append(f"Sistema encontrou pendencias: {', '.join(pendencias)}.")
    else:
        eventos.append("Sistema validou os dados sem pendencias.")

    eventos.append("Administrador analisa a solicitacao.")
    eventos.append(moderador.decidir(solicitacao, pendencias))
    eventos.append(f"Status final no sistema: {solicitacao.status}")
    return eventos


def main() -> None:
    aprovacao = SolicitacaoCadastro(
        nome="Carlos Nunes",
        email="carlos.nunes@aluno.fiap.com.br",
        cpf="12345678901",
        senha="Fiap2026",
    )
    reprova = SolicitacaoCadastro(
        nome="Lia Souza",
        email="lia@gmail.com",
        cpf="321",
        senha="abc",
    )

    print("=== Fluxo de Cadastro e Aprovacao ===")
    for evento in processar_fluxo(aprovacao):
        print(f"- {evento}")

    print("")
    for evento in processar_fluxo(reprova):
        print(f"- {evento}")


if __name__ == "__main__":
    main()
