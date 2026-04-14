from __future__ import annotations
from dataclasses import dataclass, asdict
from datetime import date
from pathlib import Path
import json


ARQUIVO = Path("habitos.json")


@dataclass
class Habito:
    nome: str
    dias_concluidos: list[str]  # lista de datas em ISO (YYYY-MM-DD)

    def registrar_hoje(self) -> None:
        hoje_str = date.today().isoformat()
        if hoje_str not in self.dias_concluidos:
            self.dias_concluidos.append(hoje_str)

    def total(self) -> int:
        return len(self.dias_concluidos)


class RastreadorHabitos:
    def __init__(self) -> None:
        self.habitos: dict[str, Habito] = {}
        self.carregar()

    def carregar(self) -> None:
        """Carrega hábitos de um arquivo JSON, se existir."""
        if not ARQUIVO.exists():
            return
        try:
            dados = json.loads(ARQUIVO.read_text(encoding="utf-8"))
            for nome, info in dados.items():
                self.habitos[nome] = Habito(
                    nome=nome,
                    dias_concluidos=info.get("dias_concluidos", []),
                )
        except (json.JSONDecodeError, OSError) as e:
            # Tratamento de erro simples, sem quebrar o programa
            print(f"Falha ao carregar dados: {e}")

    def salvar(self) -> None:
        """Salva hábitos em arquivo JSON."""
        dados = {nome: asdict(h) for nome, h in self.habitos.items()}
        try:
            ARQUIVO.write_text(json.dumps(dados, indent=2, ensure_ascii=False),
                               encoding="utf-8")
        except OSError as e:
            print(f"Falha ao salvar dados: {e}")

    def criar_habito(self, nome: str) -> None:
        if nome in self.habitos:
            print("\nHábito já existe.")
            return
        self.habitos[nome] = Habito(nome=nome, dias_concluidos=[])
        print(f"Hábito '{nome}' criado.")

    def registrar_habito(self, nome: str) -> None:
        habito = self.habitos.get(nome)
        if not habito:
            print("\nHábito não encontrado.")
            return
        habito.registrar_hoje()
        print(f"Hábito '{nome}' marcado para hoje ({date.today().isoformat()}).")

    def listar(self) -> None:
        if not self.habitos:
            print("\nNenhum hábito cadastrado.")
            return
        for h in self.habitos.values():
            print(f"- {h.nome}: {h.total()} dia(s) concluído(s).")

    def menu(self) -> None:
        while True:
            print("\n=== RASTREADOR DE HÁBITOS ===")
            print("1 - Listar hábitos")
            print("2 - Criar novo hábito")
            print("3 - Registrar hábito hoje")
            print("0 - Sair")
            opcao = input("Opção: ").strip()
            try:
                if opcao == "1":
                    self.listar()
                elif opcao == "2":
                    nome = input("Nome do hábito: ").strip()
                    if nome:
                        self.criar_habito(nome)
                elif opcao == "3":
                    nome = input("Nome do hábito: ").strip()
                    self.registrar_habito(nome)
                elif opcao == "0":
                    print("Salvando e saindo...")
                    self.salvar()
                    break
                else:
                    print("\nOpção inválida.")
            except Exception as e:
                # Tratamento genérico para evitar que qualquer erro mate o programa
                print(f"Ocorreu um erro inesperado: {e}")


if __name__ == "__main__":
    rastreador = RastreadorHabitos()
    rastreador.menu()
