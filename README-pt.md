<h1 align="center">
  📄 Otimizador e Compressor de PDF
</h1>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python Version"></a>
  <a href="https://streamlit.io/"><img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white" alt="Streamlit"></a>
  <a href="https://pymupdf.readthedocs.io/en/latest/"><img src="https://img.shields.io/badge/PyMuPDF-FFD43B?style=for-the-badge&logo=python&logoColor=darkgreen" alt="PyMuPDF"></a>
  <a href="https://github.com/somentebruno/otimizador-pdf/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License"></a>
</p>

<p align="center">
  <strong>Uma aplicação web ultrarrápida, segura e executada puramente em memória (RAM) construída com Python.</strong>
  <br>
  <i><a href="README.md">Read the English (EN) version here 🇺🇸</a></i>
</p>

<hr>

## 🚀 Funcionalidades Principais

* **Processamento 100% em Memória**: Zero I/O de disco. Seus arquivos são processados com total segurança na RAM (através de estruturas `io.BytesIO`) e nunca são salvos no HD do servidor.
* **Otimização Estrutural Agressiva**: A aplicação utiliza o poderoso roteamento interno *insert_pdf* do PyMuPDF para transplantar páginas, eliminando o inchaço provocado pelo histórico de revisões antigo (`xref`), garantindo arquivos matematicamente menores.
* **Compressão Inteligente de Imagens**: Inclui um _toggle_ para "Otimização Agressiva", que mergulha na estrutura atômica do PDF, rastreia imagens (`Pixmap`) embutidas e processa compressão _lossy_ severa (`quality=40`) em JPEGs, substituindo a necessidade de dependências pesadas externas (como Ghostscript).
* **Camada de Proteção (Safety Net)**: A lógica interna possui um sistema que confere a consistência do arquivo. Se o processo, por algum motivo exótico da linguagem PDF, gerar um arquivo mais pesado que o original, o código devolve a cópia original intacta.
* **Interface Moderna e Limpa (UI)**: Gerada usando Streamlit, a ferramenta dispõe de _drag-and-drop_ de arquivos PDF, _spinners_ de tela durante carga pesada e a exibição de métricas detalhadas de ganho após o encerramento da tarefa.

## 🛠️ Stack Tecnológico

* **Linguagem:** Python
* **Motor Web / Interface:** [Streamlit](https://streamlit.io/)
* **Core Matemático PDF:** [PyMuPDF (fitz)](https://pymupdf.readthedocs.io/en/latest/)

## ⚙️ Conheça o "Under the Hood" (Como Funciona)

Assim que você sobe um PDF, o sistema entra em ação:
1. Valida o payload de acordo com o limite de segurança configurado (`server.maxUploadSize` fixado em 50MB contra ataques de exaustão de memória - OOM).
2. Faz uma checagem rigorosa de criptografia (`is_encrypted()`); arquivos imutáveis por senha bloqueiam a esteira rapidamente e avisam o usuário.
3. Transplante: joga as páginas do PDF bruto para um contêiner limpo que não carregará históricos inúteis.
4. Se o "Modo Agressivo" (caixa térmica) estiver habilitado, ocorre um forte _downsampling_ gráfico convertendo todas as camadas pesadas em matrizes RGB leves.
5. Salva finalmente no _Stream_ com a bandeira `garbage=4` (destrói objetos não citados), `deflate=True` (comprime pacotes textuais) e `clean=True` (sanitiza páginas).

---

## 💻 Guia Base de Instalação (Getting Started)

### Pré-Requisitos:

Você precisará do **Python 3.11 ou superior** instalado no seu computador/servidor.

### Passo-a-Passo:

1. **Clone o repositório do Github:**
   ```bash
   git clone https://github.com/somentebruno/otimizador-pdf.git
   cd otimizador-pdf
   ```

2. **Crie um ambiente de desenvolvimento isolado (_virtual env_ - Extremamente recomendado):**
   ```bash
   # Para usuários Windows
   python -m venv venv
   .\venv\Scripts\activate
   
   # Para usuários Linux ou macOS
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instale os módulos via pip:**
   ```bash
   pip install -r requirements.txt
   ```

### Executando o Servidor:

Na raiz do projeto (terminal), dispare o servidor local da aplicação com:

```bash
streamlit run app.py
```

Automaticamente, uma aba será aberta no seu navegador matriz através da URL padrão: `http://localhost:8501`.

## 🧪 Como usar / Testar

1. Dê o *start* na aplicação usando o passo anterior.
2. Arraste qualquer documento ou imagem salva em `.pdf` para o local demarcado (máx. 50MB).
3. Observe as informações da tela antes de clicar.
4. Clique em **Otimizar PDF**. Use a compressão _padrão/lossless_ primeiro.
5. Verificando o log gerado na interface, caso note que o seu PDF não diminiu tanto quanto você desejava (isso ocorre muito quando o PDF não é texto puro e tem gigantescas imagens em alta resolução incorporadas ao fundo dele), experimente habilitar no _check_ a opção **🔥 Otimização Agressiva**. Em seguida otimize devagar novamente.
6. A tela fornecerá os cartões comparativos; baixe o novo arquivo modificado diretamente pelo botão gerado `.otimizado_`.

## 🔒 Segurança de Dados & Privacidade

O princípio central do `otimizador-pdf` é ser uma via expressa. Os inputs (`uploads`) não gravam _states_ nem tocam no disco permanente da máquina (`SSD/HDD`), evitando a criação de lixo residual ou comprometimento de dados sensíveis empresariais. Quando o sub-processo acaba e o navegador fecha através do _Stream Buffer_, o conteúdo coletor de *garbage/lixo* limpa a memória com o ciclo do Python.

## 📄 Licença

Projeto desenvolvido sob as diretrizes da Licença MIT.
