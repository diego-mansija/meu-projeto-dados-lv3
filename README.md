Dashboard Logístico de Monitoramento de Fretes (Nível 3)

Esta é a evolução técnica do projeto de análise de dados para o Nível 3. A aplicação deixa de ser estritamente dependente de bases locais e passa a operar de forma híbrida, integrando dados operacionais internos com indicadores econômicos em tempo real via API externa.

1.Objetivo

Desenvolver um sistema de monitoramento logístico que reage a variáveis de mercado. O objetivo é fornecer uma visão dinâmica do custo de frete e da distribuição geográfica de entregas, utilizando a cotação de moedas em tempo real para calcular o impacto financeiro nas operações de transporte.

2.Tecnologias e Ferramentas

    Ambiente de Desenvolvimento: Linux Mint Cinnamon.

    Linguagem: Python 3.12.

    Interface e Dashboard: Streamlit com componentes de atualização automática (autorefresh).

    Consumo de API: Biblioteca Requests para integração com o serviço HG Brasil Finance.

    Segurança: Gerenciamento de chaves de API através de Streamlit Secrets (TOML).

    Análise Geográfica: Visualização de coordenadas e mapeamento de rotas integrado.

    Processamento de Dados: Pandas e NumPy para lógica de interpolação entre CSV e dados da API.

3.Estrutura de Diretórios

    meu-projeto-dados-lv3/
    |
    ├── .streamlit/
    │ ├── secrets.toml # Credenciais de API (não versionado)
    ├── data/
    │ └── pedidos_logistica.csv # Dados operacionais e geográficos
    ├── src/
    │ ├── app.py # Aplicação principal (Integração CSV + API)
    │ └── gerar_dados.py # Script utilitário para geração de massa de dados
    ├── .gitignore # Proteção de credenciais e ambiente virtual
    ├── README.md # Documentação técnica
    └── requirements.txt # Dependências incluindo requests e streamlit-autorefresh

4.Funcionalidades Implementadas

Integração Híbrida de Dados: Combinação de dados estáticos de pedidos (CSV) com dados dinâmicos de câmbio (API) para cálculo de custos.

Cálculo de Frete Dinâmico: Implementação de lógica de negócio que ajusta os custos de transporte com base na flutuação econômica do mercado.

Monitoramento em Tempo Real: Sistema de auto-refresh configurado para atualizar os indicadores sem necessidade de interação manual do usuário.

Visualização Geoespacial: Mapeamento de pontos de entrega utilizando coordenadas de latitude e longitude para análise de capilaridade logística.

Segurança da Informação: Separação estrita entre o código-fonte e chaves de acesso sensíveis, utilizando variáveis de ambiente e arquivos de configuração protegidos.

5.Instruções de Instalação e Execução

5.1 Configuração do Ambiente e Chaves

Clone o repositório:

    git clone https://github.com/diego-mansija/meu-projeto-dados-lv3.git

Configure o ambiente virtual e instale as dependências:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Crie o arquivo de credenciais em .streamlit/secrets.toml e insira sua chave da API HG Brasil:

    hg_api_key = "SUA_CHAVE_AQUI"

5.2 Execução da Aplicação

Para iniciar o monitoramento local:

    streamlit run src/app.py

6.Demonstração e Acesso Online

A aplicação está hospedada no Streamlit Community Cloud e pode ser acessada através do link:

[Acesse o Dashboard Logístico Online](https://meu-projeto-dados-lv3.streamlit.app/)
