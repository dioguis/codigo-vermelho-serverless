# Atividade Individual 1: Serverless

**Disciplina:** Infraestrutura de Software  
**Curso:** Análise e Desenvolvimento de Sistemas  
**Instituição:** CESAR School  
**Aluno:** Diogo Alcelino

## 1. Sobre o projeto

Esta atividade consiste no desenvolvimento de uma função serverless utilizando AWS Lambda, com o objetivo de gerar guias de transporte de hemocomponentes.

A solução foi desenvolvida com base no contexto do projeto Rota Vital, que busca auxiliar no gerenciamento e na distribuição de componentes sanguíneos entre hemocentros e hospitais.

A função recebe dados de uma requisição, como identificação, origem, destino e hemocomponentes, e retorna uma guia de transporte em formato JSON.

## 2. Tecnologias utilizadas

- AWS Lambda
- Python 3.12
- AWS Lambda Function URL
- PowerShell
- GitHub

## 3. Estrutura do repositório

```text
codigo-vermelho-serverless/
│
├── lambda/
│   └── lambda_function.py
│
├── evidencias/
│   ├── README.md
│   └── evidencias-testes.pdf
│
└── README.md
```

## 4. Implementação

A função foi implementada em Python e publicada no AWS Lambda, utilizando o ambiente de execução Python 3.12.

Ela recebe informações por meio de eventos de teste ou requisições HTTP. Após receber os dados, gera uma estrutura JSON contendo:

- Identificador da guia;
- Status da geração;
- Origem e destino;
- Lista de hemocomponentes;
- Contador de invocações no ambiente;
- Tempo de execução.

Também foi implementada uma simulação de operação demorada, utilizando `time.sleep(5)`, para demonstrar o comportamento de timeout.

O código-fonte está disponível em `lambda/lambda_function.py`.

## 5. Testes realizados

Foram realizados os seguintes testes:

1. Invocação da função por meio de evento de teste no console AWS.
2. Observação do reaproveitamento do ambiente de execução.
3. Acesso à função por meio de uma Function URL.
4. Envio de dados por requisição HTTP POST utilizando PowerShell.
5. Simulação de timeout com tempo de execução superior ao limite configurado.
6. Alteração do timeout e repetição do teste.

As evidências estão disponíveis na pasta `evidencias/`.

## 6. Respostas às questões da atividade

### 6.1. Por que a primeira invocação pode demorar mais que as seguintes?

A primeira invocação pode apresentar maior tempo de execução devido ao cold start. Nesse processo, a AWS precisa inicializar o ambiente de execução, carregar o runtime e preparar a função para processamento.

Nos testes realizados, a primeira execução apresentou um `Init Duration` de aproximadamente 80,91 ms. Em uma execução posterior, não houve registro desse campo no log, o que é um indício de reaproveitamento de um ambiente já inicializado.

### 6.2. O que acontece com as variáveis globais entre invocações?

Foi utilizada uma variável global chamada `contador`, que é incrementada a cada execução da função.

Durante os testes, foram observados valores como 1, 3, 4 e 7 no campo `contador_invocacoes`, indicando que algumas invocações compartilharam o mesmo ambiente de execução.

Entretanto, esse comportamento não é garantido. A AWS Lambda pode reutilizar um ambiente existente ou criar um novo, fazendo com que as variáveis globais sejam inicializadas novamente.

Portanto, variáveis globais não devem ser utilizadas como mecanismo de armazenamento persistente de informações.

A opção `--warm-containers`, mencionada no contexto do SAM local, não se aplica diretamente à execução na AWS Lambda em nuvem. Nesse caso, o reaproveitamento dos ambientes é administrado pela própria AWS.

### 6.3. O que acontece quando a execução ultrapassa o timeout? Qual é o limite máximo?

Foi realizada uma simulação de operação demorada utilizando `time.sleep(5)`.

Inicialmente, o timeout da função estava configurado em 3 segundos. Ao executar a operação, a requisição retornou um erro `Internal Server Error`, demonstrando que o tempo limite foi ultrapassado.

Em seguida, o timeout foi alterado para 10 segundos. Ao repetir o teste, a função conseguiu concluir a execução com sucesso.

O limite máximo de execução de uma função AWS Lambda é de 15 minutos (900 segundos). Para operações que ultrapassem esse período ou que demandem processamento mais longo, é possível utilizar serviços como AWS Step Functions e filas SQS, permitindo processamento assíncrono.

### 6.4. Quanto custaria executar 1 milhão de invocações?

Considerando os valores apresentados na atividade para a região us-east-1:

- Preço por milhão de requisições: US$ 0,20.
- Preço por GB-segundo: US$ 0,0000166667.
- Memória configurada: 128 MB.
- Tempo médio considerado: 100 ms.

Primeiro, convertemos os valores:

- 128 MB = 0,125 GB.
- 100 ms = 0,1 segundo.

Cálculo do consumo:

1.000.000 × 0,125 × 0,1 = 12.500 GB-segundos.

Cálculo do custo de processamento:

12.500 × 0,0000166667 = US$ 0,2083.

Cálculo total:

US$ 0,20 + US$ 0,2083 = **US$ 0,4083**.

Assim, o custo estimado seria de aproximadamente **US$ 0,41**, sem considerar eventuais cobranças adicionais ou benefícios de franquias gratuitas.

### 6.5. Em qual situação essa função poderia ser utilizada no Rota Vital?

A função poderia ser utilizada após a aprovação de uma solicitação de hemocomponentes por um hospital.

Após a aprovação, o sistema poderia acionar a função para gerar automaticamente uma guia de transporte contendo a identificação da solicitação, a origem, o destino e os componentes sanguíneos envolvidos.

Essa abordagem permite executar uma tarefa específica sob demanda, sem a necessidade de manter um servidor permanentemente ativo para esse processamento.

## 7. Declaração de uso de inteligência artificial

Foi utilizada a ferramenta ChatGPT como apoio durante o desenvolvimento da atividade, principalmente para compreender os conceitos de serverless, estruturar o código Python, planejar os testes e organizar a documentação.

O código foi implantado e testado pelo aluno na AWS Lambda. Os resultados foram verificados por meio do console AWS, dos logs de execução e de requisições HTTP realizadas no PowerShell.

A utilização da ferramenta ocorreu como apoio ao processo de aprendizagem e desenvolvimento, com revisão e validação das implementações realizadas.

## 8. Repositório

Código-fonte e evidências disponíveis em:

https://github.com/dioguis/codigo-vermelho-serverless
