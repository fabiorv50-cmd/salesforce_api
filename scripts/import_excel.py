import sys
from pathlib import Path
import pandas as pd

# Garante que a pasta raiz do projeto esteja no sys.path para importar 'app'
RAIZ_PROJETO = Path(__file__).resolve().parent.parent
sys.path.append(str(RAIZ_PROJETO))

from app.services.leads import criar_ou_atualizar_lead


def importar_planilha_leads(caminho_arquivo: str) -> None:
    arquivo = Path(caminho_arquivo)
    if not arquivo.exists():
        raise FileNotFoundError(f"Planilha não encontrada: {arquivo}")

    if arquivo.suffix.lower() == ".csv":
        df = pd.read_csv(arquivo, dtype=str).fillna("")
    else:
        df = pd.read_excel(arquivo, dtype=str).fillna("")

    # Colunas esperadas na planilha: nome, sobrenome, empresa, email, telefone
    criados = 0
    atualizados = 0
    erros = 0

    print(f"Iniciando importação de {len(df)} registros de '{arquivo.name}'...\n")

    for idx, linha in df.iterrows():
        sobrenome = str(linha.get("sobrenome", "")).strip()
        empresa = str(linha.get("empresa", "")).strip()

        if not sobrenome or not empresa:
            print(f"[Linha {idx + 2}] Ignorada: 'sobrenome' e 'empresa' são obrigatórios na Salesforce.")
            erros += 1
            continue

        try:
            res = criar_ou_atualizar_lead(
                first_name=str(linha.get("nome", "")).strip(),
                last_name=sobrenome,
                company=empresa,
                email=str(linha.get("email", "")).strip() or None,
                phone=str(linha.get("telefone", "")).strip() or None,
            )
            if res["acao"] == "criado":
                criados += 1
            else:
                atualizados += 1
            print(f"[Linha {idx + 2}] {sobrenome} ({empresa}) -> {res['acao'].upper()} (ID: {res['id']})")
        except Exception as exc:
            erros += 1
            print(f"[Linha {idx + 2}] Erro ao processar {sobrenome}: {exc}")

    print("\n--- Resumo da Importação ---")
    print(f"Criados: {criados} | Atualizados: {atualizados} | Erros/Ignorados: {erros}")


if __name__ == "__main__":
    # Cria um CSV de exemplo automaticamente se ainda não existir para você testar
    exemplo_csv = RAIZ_PROJETO / "scripts" / "leads_exemplo.csv"
    if not exemplo_csv.exists():
        exemplo_csv.write_text(
            "nome,sobrenome,empresa,email,telefone\n"
            "Marcos,Oliveira,Fazenda Santa Luzia,marcos@santaluzia.com.br,64999110001\n"
            "Fernanda,Costa,Agropecuária Cerrado,fernanda@cerradoagro.com.br,64999110002\n",
            encoding="utf-8",
        )

    importar_planilha_leads(str(exemplo_csv))