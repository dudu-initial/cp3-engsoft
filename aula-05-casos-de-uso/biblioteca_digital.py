from dataclasses import dataclass


@dataclass
class Livro:
    titulo: str
    autor: str
    isbn: str
    copias_disponiveis: int


@dataclass
class Usuario:
    nome: str
    rm: str


class BibliotecaDigital:
    def __init__(self) -> None:
        self.catalogo: dict[str, Livro] = {}
        self.emprestimos: dict[str, list[str]] = {}

    def cadastrar_livro(self, livro: Livro) -> None:
        self.catalogo[livro.isbn] = livro

    def listar_disponiveis(self) -> list[Livro]:
        return [livro for livro in self.catalogo.values() if livro.copias_disponiveis > 0]

    def emprestar(self, usuario: Usuario, isbn: str) -> str:
        livro = self.catalogo[isbn]
        if livro.copias_disponiveis == 0:
            return f"Emprestimo negado: '{livro.titulo}' indisponivel."
        livro.copias_disponiveis -= 1
        self.emprestimos.setdefault(usuario.rm, []).append(isbn)
        return f"Emprestimo aprovado para {usuario.nome}: '{livro.titulo}'."

    def devolver(self, usuario: Usuario, isbn: str) -> str:
        livro = self.catalogo[isbn]
        if isbn not in self.emprestimos.get(usuario.rm, []):
            return f"Devolucao negada: o livro '{livro.titulo}' nao estava com {usuario.nome}."
        self.emprestimos[usuario.rm].remove(isbn)
        livro.copias_disponiveis += 1
        return f"Devolucao concluida por {usuario.nome}: '{livro.titulo}'."


def main() -> None:
    biblioteca = BibliotecaDigital()
    livros = [
        Livro("Engenharia de Software Moderna", "Marco Tulio Valente", "9788550802539", 2),
        Livro("Clean Code", "Robert C. Martin", "9780132350884", 1),
        Livro("Python Fluente", "Luciano Ramalho", "9788575224620", 1),
    ]

    for livro in livros:
        biblioteca.cadastrar_livro(livro)

    usuario = Usuario("Beatriz Lima", "RM558819")

    print("=== Biblioteca Digital ===")
    print("Catalogo inicial:")
    for livro in biblioteca.listar_disponiveis():
        print(f"- {livro.titulo} ({livro.copias_disponiveis} copia(s))")

    print("")
    print(biblioteca.emprestar(usuario, "9780132350884"))
    print(biblioteca.emprestar(usuario, "9788550802539"))
    print("")
    print("Catalogo apos emprestimos:")
    for livro in biblioteca.catalogo.values():
        print(f"- {livro.titulo}: {livro.copias_disponiveis} copia(s) disponivel(is)")

    print("")
    print(biblioteca.devolver(usuario, "9780132350884"))
    print("")
    print("Emprestimos ativos por usuario:")
    for rm, itens in biblioteca.emprestimos.items():
        print(f"- {rm}: {len(itens)} item(ns)")


if __name__ == "__main__":
    main()
