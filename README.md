# 📂 Organizador Automático de Downloads

Este projeto é um script em Python desenvolvido para automatizar a limpeza e organização da pasta de Downloads. O script identifica os ficheiros através das suas extensões e move-os para pastas específicas dentro da diretoria de Documentos.

## 🚀 Funcionalidades

- **Triagem por Extensão:** Utiliza um dicionário de regras para mapear extensões (como `.jpg`, `.pdf`, `.xlsx`) para as suas respetivas pastas.
- **Auditoria com Logging:** Regista todas as ações num ficheiro `organizador.log`, permitindo rastrear o que foi movido e quando.
- **Segurança de Execução:** - Verifica se o item é um ficheiro ou pasta antes de processar.
  - Normaliza as extensões para minúsculas (evita erros entre `.JPG` e `.jpg`).
  - Cria automaticamente as pastas de destino caso estas não existam.
- **Fallback (Outros):** Ficheiros com extensões não mapeadas são movidos para uma pasta chamada "Outros", mantendo a pasta de Downloads sempre limpa.

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **Bibliotecas Standard (nativas):**
  - `os`: Manipulação de caminhos e verificação de diretórios.
  - `shutil`: Operações de alto nível em ficheiros (mover e copiar).
  - `logging`: Registo de eventos e depuração.

## 📋 Como Configurar e Usar

1. **Clonar o repositório:**
   ```bash
   git clone [https://github.com/GusttavoFerreiraEng/automa-ao_dowloads.git](https://github.com/GusttavoFerreiraEng/automa-ao_dowloads.git)