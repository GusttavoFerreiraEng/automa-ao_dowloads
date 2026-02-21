import os
import shutil
import logging

logging.basicConfig(
    filename='organizador.log', 
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
regras = {
    '.jpg': 'Imagens',
    '.png': 'Imagens',
    '.pdf': 'Documentos',
    '.docx': 'Documentos',
    '.xlsx': 'Planilhas'
}

arquivos = os.listdir(r"C:\Users\kleve\Downloads") #procura os arquivos na pasta de downloads do usuário

def organizar_arquivos():
    for arquivo in arquivos:
        origem = os.path.join(r"C:\Users\kleve\Downloads", arquivo) #caminho completo do arquivo na pasta downloads

        if os.path.isdir(origem): # garante que o item é um arquivo, não uma pasta
            continue

        extensao = os.path.splitext(arquivo)[1].lower() # extrai a extensão do arquivo e converte para minúscula

        if extensao in regras:
            pasta_destino = regras[extensao] # obtém a pasta de destino com base na extensão do arquivo
           
            destino = os.path.join(r"C:\Users\kleve\Documentos", pasta_destino, arquivo) 
            logging.info(f"MOVIMENTAÇÃO: {arquivo} movido para {pasta_destino}")
            os.makedirs(os.path.dirname(destino), exist_ok=True) #cria a pasta de destino se ela não existir
            shutil.move(origem, destino) #move o arquivo para a pasta de destino
        else:
            logging.warning(f"IGNORADO: {arquivo} tem extensão desconhecida ({extensao})")
            destino = os.path.join(r"C:\Users\kleve\Documentos", "Outros", arquivo)
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            shutil.move(origem, destino)

organizar_arquivos()

# Este código organiza os arquivos na pasta de downloads do usuário, movendo-os para pastas específicas com base em suas extensões. As regras de organização são definidas no dicionário 'regras', onde as chaves são as extensões dos arquivos e os valores são os nomes das pastas de destino. O código percorre os arquivos na pasta de downloads, verifica suas extensões e move-os para as pastas correspondentes na pasta de documentos do usuário.

# O código também registra as ações realizadas em um arquivo de log chamado 'organizador.log', incluindo informações sobre os arquivos movidos e quaisquer arquivos ignorados devido a extensões desconhecidas. Se um arquivo tiver uma extensão que não está definida nas regras, ele será movido para uma pasta chamada "Outros".