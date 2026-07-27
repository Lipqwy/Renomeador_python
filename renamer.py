# Logica de renomeacao
import json
from pathlib import Path # Navegar por pastas e arq

def listar_arquivos(pasta: str) -> list[Path]:
    p = Path(pasta)
    return [f for f in p.iterdir() if f.is_file() and not f.name.startswith(".")]
    '''
    p.iterdir() percorre tudo que está dentro da pasta — arquivos e subpastas.
    f.is_file() filtra só os arquivos.
    '''

def gerar_novo_nome(arquivo: Path, prefixo:str, numero: int) -> str:
    extensao = arquivo.suffix.lower() # pega a extensao e deixa em Minusculo
    return f"{prefixo}_{numero:03d}{extensao}"

def renomear_arquivos(pasta: str, prefixo: str) -> None:
    arquivos = listar_arquivos(pasta)
    log = []

    for i , arquivo in enumerate(arquivos, start=1):
        novo_nome = gerar_novo_nome(arquivo, prefixo, i)
        novo_caminho = arquivo.parent / novo_nome # A pasta onde o arq está e (/) junta a pasta com o novo nome
        

        log.append({
            "original":arquivo.name,
            "novo":novo_nome
        })

        arquivo.rename(novo_caminho) # renomeia o arq
        print(f" {arquivo.name} -> {novo_nome}")


    log_path = Path(pasta) / "undo_log.json"
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=2)

    print(f" \nlog Salvo em: {log_path}")