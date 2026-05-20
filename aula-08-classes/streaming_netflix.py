from dataclasses import dataclass, field


@dataclass
class Midia:
    titulo: str
    genero: str
    classificacao: int


@dataclass
class Filme(Midia):
    duracao_minutos: int


@dataclass
class Serie(Midia):
    temporadas: int
    episodios_por_temporada: int


@dataclass
class Plano:
    nome: str
    telas_simultaneas: int


@dataclass
class Usuario:
    nome: str
    plano: Plano
    favoritos: list[str] = field(default_factory=list)


class Catalogo:
    def __init__(self) -> None:
        self.midias: list[Midia] = []

    def adicionar(self, midia: Midia) -> None:
        self.midias.append(midia)

    def buscar_por_genero(self, genero: str) -> list[Midia]:
        return [midia for midia in self.midias if midia.genero.lower() == genero.lower()]


class PlayerStreaming:
    def reproduzir(self, usuario: Usuario, midia: Midia) -> str:
        return (
            f"{usuario.nome} iniciou '{midia.titulo}' "
            f"com o plano {usuario.plano.nome} ({usuario.plano.telas_simultaneas} tela(s))."
        )

    def favoritar(self, usuario: Usuario, midia: Midia) -> None:
        usuario.favoritos.append(midia.titulo)


def main() -> None:
    plano = Plano("Premium", 4)
    usuario = Usuario("Fernanda", plano)
    catalogo = Catalogo()
    player = PlayerStreaming()

    catalogo.adicionar(Filme("Interestelar", "ficcao", 12, 169))
    catalogo.adicionar(Serie("Dark", "ficcao", 16, 3, 10))
    catalogo.adicionar(Filme("Soul", "animacao", 10, 100))

    sugestoes = catalogo.buscar_por_genero("ficcao")

    print("=== Sistema de Streaming ===")
    print(f"Perfil ativo: {usuario.nome} - Plano {usuario.plano.nome}")
    print("Sugestoes para o genero 'ficcao':")
    for midia in sugestoes:
        print(f"- {midia.titulo} (classificacao {midia.classificacao})")

    print("")
    print(player.reproduzir(usuario, sugestoes[0]))
    player.favoritar(usuario, sugestoes[0])
    player.favoritar(usuario, sugestoes[1])

    print("")
    print("Lista de favoritos:")
    for titulo in usuario.favoritos:
        print(f"- {titulo}")


if __name__ == "__main__":
    main()
