# ⚡ Antevê

> **Veja o pico antes da multa.**

O **Antevê** é uma aplicação web de análise e previsão de demanda elétrica, desenvolvida para apoiar empresas do **Grupo A** no acompanhamento do consumo e no controle dos custos relacionados à ultrapassagem de demanda contratada.

A partir da importação de arquivos de memória de massa, o sistema organiza as medições, identifica períodos críticos, estima os custos de ultrapassagem e utiliza modelos de Machine Learning para projetar o comportamento típico da demanda no mês seguinte. Também oferece um simulador para comparar contratos e avaliar alternativas de custo.

<p align="center">
  <a href="http://13.184.238.6:3000"><strong>🚀 Acessar demonstração online</strong></a>
</p>

## 📌 Visão geral

Empresas do Grupo A contratam uma demanda de energia junto à distribuidora. Quando a potência medida ultrapassa o limite permitido, podem ocorrer cobranças adicionais. Por isso, acompanhar apenas o consumo total não é suficiente: é necessário entender os picos de potência, quando acontecem e como afetam a fatura.

O Antevê transforma os registros da memória de massa em informações para apoiar essa análise. O usuário pode importar os dados, configurar os parâmetros do contrato e acompanhar indicadores, gráficos, alertas e simulações em uma única interface.

## ✨ Funcionalidades

- **Importação de memória de massa:** leitura e validação de arquivos CSV, incluindo formatos de distribuidora tratados pela aplicação e arquivo de exemplo.
- **Painel de indicadores:** resumo do período, consumo, maior demanda registrada, meses com ultrapassagem e estimativa dos custos.
- **Análise mensal:** comparação entre demanda contratada, pico registrado e limite de tolerância, com identificação dos meses dentro do contrato, acima da contratada ou com multa.
- **Análise de picos:** visualização da distribuição dos picos e dos horários de maior demanda.
- **Previsão de demanda:** estimativa do consumo e do pico típico do próximo mês por meio de modelos LightGBM.
- **Análise de risco:** classificação do risco de ultrapassagem considerando a previsão e o histórico do mesmo mês em anos anteriores.
- **Simulador de contrato:** comparação de diferentes valores de demanda contratada, custos estimados, multas e economia potencial.
- **Alertas e recomendações:** destaque para situações que merecem atenção com base nos dados analisados.
- **Configurações:** ajuste da demanda contratada, tarifa e parâmetros utilizados nos cálculos.

## 🧠 Machine Learning e previsão de demanda

O módulo de previsão utiliza **LightGBM**, uma biblioteca de Gradient Boosting baseada em árvores de decisão. O projeto disponibiliza três modelos:

| Modelo | Finalidade |
|---|---|
| `modelo_lgbm.txt` | Estimativa central da demanda. |
| `modelo_p10.txt` | Estimativa do quantil de 10%, usada na faixa inferior. |
| `modelo_p90.txt` | Estimativa do quantil de 90%, usada na faixa superior. |

A previsão é feita hora a hora. Para estimar cada ponto, o modelo recebe variáveis temporais e informações derivadas do histórico:

- hora do dia, dia da semana e mês;
- indicação de fim de semana;
- demanda registrada 1, 24 e 168 horas antes;
- média das últimas 24 horas.

Os modelos foram treinados com dados reais de medição do conjunto **Building Data Genome 2 (BDG2)**, utilizando o edifício `Bobcat_office_Melody`. O período de treinamento documentado vai de janeiro de 2016 a junho de 2017, e o período de teste, não utilizado no treinamento, vai de julho a dezembro de 2017.

Na avaliação documentada para previsão da próxima hora, o modelo apresentou erro médio de **2,76 kW (MAPE de 6,0%)**. Os modelos P10 e P90 também permitem apresentar uma faixa estimada, em vez de somente um valor central.

**Como o risco é calculado:** a previsão do modelo representa o comportamento típico esperado e não garante a antecipação de picos súbitos. Por isso, a classificação de risco do próximo mês também considera a frequência de ultrapassagens observada para aquele mesmo mês no histórico importado. Essa combinação evita tratar a previsão isoladamente como garantia contra multas.

> Os resultados do modelo refletem a base e o período de avaliação documentados. O desempenho pode variar conforme as características e a qualidade dos dados fornecidos por cada instalação.

Mais detalhes técnicos estão em [`backend/model/README.md`](backend/model/README.md).

## 🛠️ Tecnologias utilizadas

### Backend e processamento de dados

| Tecnologia | Utilização no projeto |
|---|---|
| **Python 3.13** | Linguagem utilizada na implementação do backend e das rotinas de análise. |
| **FastAPI** | Construção da API REST que disponibiliza os recursos de configuração, importação, análise, previsão e alertas. |
| **Pandas** | Leitura, tratamento, organização e análise das séries temporais de medições. |
| **LightGBM** | Treinamento e execução dos modelos de Machine Learning usados na previsão de demanda. |
| **Uvicorn** | Servidor ASGI responsável por executar a aplicação FastAPI. |

### Frontend e visualização

| Tecnologia | Utilização no projeto |
|---|---|
| **Next.js 16** | Estrutura da aplicação web, com App Router. |
| **React 19** | Construção da interface por componentes. |
| **TypeScript** | Tipagem estática para organizar dados, propriedades e interações da aplicação. |
| **Tailwind CSS 4** | Estilização e construção do layout responsivo. |
| **Recharts** | Construção dos gráficos de consumo, demanda, picos e simulações. |
| **TanStack Query** | Gerenciamento das consultas à API e dos estados de carregamento e atualização dos dados. |
| **Vitest** | Execução dos testes automatizados do frontend. |

### Infraestrutura e testes

- **Docker e Docker Compose:** empacotamento e execução do frontend e backend em serviços separados, com comunicação pela rede interna do Compose.
- **Pytest:** testes automatizados do backend.
- **pytest-bdd:** cenários de teste escritos no formato Behavior-Driven Development (BDD).
- **HTTPX:** suporte aos testes das rotas da API.

## 🏗️ Organização e arquitetura

O projeto separa a interface da lógica de processamento, mantendo responsabilidades distintas entre frontend e backend.

```text
eficienciaEnergetica/
├── backend/
│   ├── app/
│   │   ├── controllers/   # Endpoints e entrada das requisições
│   │   ├── services/      # Regras de negócio, análise e previsão
│   │   └── repositories/  # Leitura e persistência dos dados
│   ├── data/              # Dados e configurações da aplicação
│   ├── exemplos/          # Arquivos de memória de massa para demonstração
│   ├── model/             # Modelos LightGBM e documentação
│   └── tests/             # Testes unitários e cenários BDD
│
├── frontend/
│   ├── src/
│   │   ├── app/           # Rotas e páginas (Next.js App Router)
│   │   ├── components/    # Componentes reutilizáveis e gráficos
│   │   ├── telas/         # Telas e composição das funcionalidades
│   │   └── api/           # Cliente HTTP, tipos e hooks de consulta
│   └── docs/              # Especificações e protótipos
│
└── docker-compose.yml
```

**Fluxo simplificado:** o usuário importa a memória de massa pela interface Next.js; o frontend envia os dados à API FastAPI; o backend valida e processa as medições com Pandas, executa as regras de análise e consulta os modelos LightGBM quando necessário. Os resultados retornam à interface para apresentação em indicadores, gráficos, alertas e simulações.

## 🐳 Como executar com Docker

### Pré-requisitos

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) ou Docker Engine com Docker Compose.
- Git.

### 1. Clone o repositório

```bash
git clone https://github.com/NicolasBarbosaz/eficienciaEnergetica.git
cd eficienciaEnergetica
```

### 2. Inicie os serviços

Na raiz do projeto, execute:

```bash
docker compose up --build
```

O Compose constrói e inicia os dois serviços. O frontend depende do health check da API, evitando iniciar antes de o backend estar saudável.

### 3. Acesse a aplicação

| Serviço | Endereço |
|---|---|
| Aplicação web | http://localhost:3000 |
| Documentação interativa da API | http://localhost:8000/docs |
| Especificação OpenAPI | http://localhost:8000/openapi.json |

Para executar em segundo plano:

```bash
docker compose up --build -d
```

Para acompanhar os logs:

```bash
docker compose logs -f
```

Para parar os serviços:

```bash
docker compose down
```

Os dados persistentes ficam no volume Docker `anteve_dados`. O comando `docker compose down` preserva esse volume. Para removê-lo junto com os contêineres, use `docker compose down -v` — isso apaga os dados persistidos.

## 🧪 Testes

**Backend** — na pasta `backend`, com as dependências instaladas:

```bash
pytest -q
```

**Frontend** — na pasta `frontend`:

```bash
npm run lint
npm test
npm run build
```

Os testes do projeto cobrem funcionalidades como importação e validação de arquivos, configuração de demanda, indicadores, estimativa de custos, análise, previsão e alertas.

## 📚 Documentação adicional

- [`backend/model/README.md`](backend/model/README.md) — dados utilizados, treinamento, variáveis de entrada, avaliação e limitações dos modelos.
- [`frontend/docs/frontend-spec.md`](frontend/docs/frontend-spec.md) — especificação do frontend.
- [`frontend/docs/prototipo/LEIA-ME.md`](frontend/docs/prototipo/LEIA-ME.md) — orientações sobre os protótipos visuais.

---

Desenvolvido como projeto acadêmico de eficiência energética, integrando desenvolvimento web, processamento de dados e Machine Learning para apoiar a tomada de decisão sobre demanda elétrica.
