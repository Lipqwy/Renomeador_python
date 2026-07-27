from renamer import listar_arquivos, gerar_novo_nome, renomear_arquivos

pasta = input("Caminho da pasta: ")
prefixo = input("Prefixo (ex: foto, doc, arquivo..): ")
arquivos = listar_arquivos(pasta)

print("\n--- PREVIEW ---")

for i, arquivo in enumerate(arquivos, start=1):
    #tamanho = arquivo.stat().st_size / 1024 # converte bytes em kb
    novo_nome = gerar_novo_nome(arquivo, prefixo, i)
    print(f"{arquivo.name:<50} -> {novo_nome}")
confirmacao = input("\nConfirmar renomeação ? (s/n): ")
if confirmacao.lower() == "s":
    renomear_arquivos(pasta,prefixo)
else:
    print("Cancelado.")
