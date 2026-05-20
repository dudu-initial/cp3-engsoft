from dataclasses import dataclass
from time import perf_counter


@dataclass
class WorkoutSession:
    athlete: str
    goal: str
    duration_minutes: int
    average_heart_rate: int
    water_breaks: int
    has_warmup: bool
    perceived_effort: int
    injuries_flagged: bool = False


FUNCTIONAL_REQUIREMENTS = {
    "RF01": ("O treino deve incluir aquecimento.", lambda session: session.has_warmup),
    "RF02": (
        "A duracao precisa ficar entre 30 e 90 minutos.",
        lambda session: 30 <= session.duration_minutes <= 90,
    ),
    "RF03": (
        "A frequencia cardiaca media precisa ficar na zona alvo do objetivo.",
        lambda session: 125 <= session.average_heart_rate <= 165,
    ),
    "RF04": (
        "O aluno deve registrar ao menos uma pausa para agua a cada 30 minutos.",
        lambda session: session.water_breaks >= max(1, session.duration_minutes // 30),
    ),
    "RF05": (
        "O esforco percebido deve permanecer entre 4 e 8 na escala de 0 a 10.",
        lambda session: 4 <= session.perceived_effort <= 8,
    ),
    "RF06": (
        "O treino nao deve ser liberado quando houver risco de lesao informado pelo aluno.",
        lambda session: not session.injuries_flagged,
    ),
}


def validate_session(session: WorkoutSession) -> tuple[list[tuple[str, str, bool]], float]:
    start_time = perf_counter()
    results = []
    for identifier, (description, rule) in FUNCTIONAL_REQUIREMENTS.items():
        results.append((identifier, description, rule(session)))
    elapsed = perf_counter() - start_time
    return results, elapsed


def build_report(session: WorkoutSession) -> str:
    functional_results, elapsed = validate_session(session)
    total_success = sum(1 for _, _, status in functional_results if status)

    non_functional_results = [
        ("RNF01", "A validacao deve responder em menos de 1 segundo.", elapsed < 1.0),
        ("RNF02", "O relatorio deve ser legivel em texto simples no terminal.", True),
        (
            "RNF03",
            "O resumo final deve consolidar a quantidade de regras aprovadas.",
            total_success == len(functional_results),
        ),
    ]

    lines = [
        "=== GymTrack - Validador de Treino ===",
        f"Atleta: {session.athlete}",
        f"Objetivo: {session.goal}",
        f"Duracao: {session.duration_minutes} minutos",
        f"Frequencia cardiaca media: {session.average_heart_rate} bpm",
        f"Pausas para agua: {session.water_breaks}",
        "",
        "Requisitos funcionais:",
    ]

    for identifier, description, status in functional_results:
        label = "OK" if status else "AJUSTAR"
        lines.append(f"[{label}] {identifier} - {description}")

    lines.append("")
    lines.append("Requisitos nao funcionais:")
    for identifier, description, status in non_functional_results:
        label = "OK" if status else "AJUSTAR"
        lines.append(f"[{label}] {identifier} - {description}")

    final_status = "Treino aprovado." if total_success == len(functional_results) else "Treino precisa de revisao."
    lines.extend(
        [
            "",
            f"Resultado: {total_success}/{len(functional_results)} requisitos funcionais aprovados.",
            f"Tempo de resposta: {elapsed:.6f} segundos.",
            f"Status final: {final_status}",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    session = WorkoutSession(
        athlete="Ana Martins",
        goal="condicionamento e resistencia",
        duration_minutes=50,
        average_heart_rate=148,
        water_breaks=2,
        has_warmup=True,
        perceived_effort=7,
    )
    print(build_report(session))


if __name__ == "__main__":
    main()
