from dataclasses import dataclass


@dataclass
class Conta:
    titular: str
    saldo: float


class ServicoAntifraude:
    def validar(self, token: str, valor: float) -> bool:
        return token == "123456" and valor <= 3000


class Notificador:
    @staticmethod
    def enviar(comprovante: str) -> None:
        print(f"Notificador -> Cliente: {comprovante}")


class AppNubank:
    def __init__(self) -> None:
        self.antifraude = ServicoAntifraude()
        self.notificador = Notificador()

    def transferir(self, origem: Conta, destino: Conta, valor: float, token: str) -> None:
        print(f"Cliente -> App: solicitar transferencia de R$ {valor:.2f}")
        print("App -> Antifraude: validar token e limite")
        if not self.antifraude.validar(token, valor):
            print("Antifraude -> App: transferencia bloqueada")
            print("App -> Cliente: operacao negada por seguranca")
            return

        print("Antifraude -> App: transferencia liberada")
        if origem.saldo < valor:
            print("App -> Cliente: saldo insuficiente")
            return

        print("App -> Conta origem: debitar valor")
        origem.saldo -= valor
        print("App -> Conta destino: creditar valor")
        destino.saldo += valor
        comprovante = (
            f"Transferencia concluida de {origem.titular} para {destino.titular} no valor de R$ {valor:.2f}"
        )
        print("App -> Notificador: enviar comprovante")
        self.notificador.enviar(comprovante)


def main() -> None:
    conta_origem = Conta("Eduardo", 1850.00)
    conta_destino = Conta("Marina", 720.00)
    app = AppNubank()

    print("=== Sequencia de Transferencia Nubank ===")
    app.transferir(conta_origem, conta_destino, 250.00, "123456")
    print("")
    app.transferir(conta_origem, conta_destino, 3500.00, "123456")
    print("")
    print(f"Saldo final de {conta_origem.titular}: R$ {conta_origem.saldo:.2f}")
    print(f"Saldo final de {conta_destino.titular}: R$ {conta_destino.saldo:.2f}")


if __name__ == "__main__":
    main()
