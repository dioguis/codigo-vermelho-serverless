# Código Vermelho Serverless

**Atividade Individual 1: Serverless**  
**Disciplina:** Infraestrutura de Software  
**Curso:** Análise e Desenvolvimento de Sistemas  
**Aluno:** Diogo Felipe da Silva Alcelino  
**Período:** 2026.2

## 1. Sobre o projeto

Este repositório contém minha implementação individual da atividade de Serverless, utilizando AWS Lambda e Python.

Escolhi o nome **Código Vermelho** porque ele também é o nome do projeto que desenvolvemos no Projeto Integrador do curso. Como a atividade de Serverless permite explorar uma funcionalidade que poderia ser aplicada ao contexto de uma solução, resolvi me inspirar nesse projeto e desenvolver uma pequena demonstração relacionada ao Rota Vital.

O Rota Vital é uma proposta de sistema voltada à gestão e ao transporte de hemocomponentes. Nesta atividade, a função serverless simula a geração de uma guia de transporte após o recebimento de uma solicitação.

É importante destacar que esta é uma implementação individual, desenvolvida especificamente para atender aos requisitos da atividade.

## 2. Tecnologias utilizadas

- Python 3.12
- AWS Lambda
- AWS Lambda Function URL
- Amazon CloudWatch
- PowerShell para realizar as chamadas HTTP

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

A pasta lambda contém o código da função. A pasta evidencias reúne os registros dos testes realizados durante a atividade.

## 4. Implementação

A função foi criada no AWS Lambda, utilizando Python 3.12 e a região us-east-1.

Sua principal responsabilidade é receber uma solicitação e gerar uma guia de transporte com as informações necessárias, como:

- Identificador da requisição;
- Origem do transporte;
- Destino;
- Hemocomponentes solicitados;
- Status da guia.

Além disso, a implementação possui um contador global para observar o comportamento do ambiente de execução entre diferentes invocações.

Também foi adicionada uma condição que simula uma operação demorada, permitindo testar o comportamento da função quando o tempo de execução ultrapassa o limite configurado.

## 5. Como a função funciona

A função recebe os dados de uma solicitação e utiliza essas informações para montar uma resposta em formato JSON.

Um exemplo de entrada é:

```json
{
  "requisicaoId": "REQ-001",
  "origem": "Hemocentro Recife",
  "destino": "Hospital Português",
  "hemocomponentes": [
    {
      "tipo": "Concentrado de Hemácias",
      "tipoSanguineo": "O-",
      "quantidade": 2
    }
  ]
}
```

Após o processamento, a função retorna uma guia com status GERADA, além do contador de invocações e do tempo de execução.

A implementação também permite enviar o campo demorar como verdadeiro para simular uma operação que leva cinco segundos.

## 6. Testes e experimentos

Os testes foram realizados diretamente na AWS Lambda e por meio da Function URL disponibilizada pelo serviço.

### 6.1. Primeira e segunda invocação

Na primeira execução registrada, o CloudWatch apresentou:

- Init Duration: 80,91 ms;
- Duration: 2,10 ms;
- Memória utilizada: 31 MB.

Na segunda execução registrada, os resultados foram:

- Duration: 36,81 ms;
- Memória utilizada: 32 MB;
- Sem registro de um novo Init Duration.

A primeira execução teve o tempo de inicialização do ambiente registrado separadamente. Na segunda, não houve um novo registro de inicialização, o que é compatível com o reaproveitamento de um ambiente já inicializado.

Isso demonstra uma característica importante do Serverless: o ambiente pode ser reutilizado entre invocações, mas esse reaproveitamento não é garantido.

### 6.2. Variável global e reaproveitamento do ambiente

Foi criado um contador global chamado contador_invocacoes, incrementado a cada execução da função.

Durante os testes, foram observados valores como 1, 3, 4 e 7.

O comportamento mostra que uma variável global pode manter seu valor quando o mesmo ambiente de execução é reutilizado. Entretanto, caso a AWS crie um novo ambiente, essa variável será inicializada novamente.

Portanto, não é seguro utilizar variáveis globais como mecanismo de armazenamento permanente ou compartilhado de informações.

Não realizei uma comparação controlada utilizando o parâmetro --warm-containers, pois optei por executar a atividade diretamente na AWS Lambda, em vez de utilizar o ambiente local do AWS SAM.

### 6.3. Teste de timeout

Para testar o limite de execução, utilizei a condição que faz a função aguardar cinco segundos antes de continuar o processamento.

Inicialmente, configurei o timeout da função para três segundos. Como a operação simulada ultrapassava esse limite, a execução foi interrompida e retornou um erro.

Depois, aumentei o timeout para dez segundos e repeti a chamada. Dessa vez, a função conseguiu concluir o processamento e retornar a guia normalmente.

O limite máximo de execução de uma função AWS Lambda é de 15 minutos. Para operações que precisam de mais tempo, é possível utilizar alternativas como processamento assíncrono, filas SQS e AWS Step Functions.

### 6.4. Estimativa de custo

Para estimar o custo, considerei um cenário hipotético com:

- 1.000.000 de invocações;
- Memória configurada de 128 MB;
- Tempo médio de execução de 100 ms.

Considerando os valores de referência da AWS Lambda na região us-east-1:

**Cálculo do processamento:**

128 MB equivalem a 0,125 GB.

1.000.000 × 0,125 GB × 0,1 segundo = 12.500 GB-s.

Considerando o valor de US$ 0,0000166667 por GB-s:

12.500 × US$ 0,0000166667 = aproximadamente US$ 0,21.

**Custo das requisições:**

1.000.000 × US$ 0,20 por milhão de requisições = US$ 0,20.

**Custo total estimado:**

US$ 0,21 + US$ 0,20 = **aproximadamente US$ 0,41**.

Essa estimativa considera apenas o processamento e as requisições da função, sem incluir possíveis cobranças adicionais de outros serviços ou considerar a franquia gratuita da AWS.

### 6.5. Aplicação no contexto do Rota Vital

A função desenvolvida poderia ser utilizada no Rota Vital após a aprovação de uma solicitação de hemocomponentes.

Nesse cenário, o sistema enviaria os dados da solicitação para a função, que ficaria responsável por gerar uma guia de transporte contendo a origem, o destino e os hemocomponentes envolvidos.

A utilização de Serverless seria interessante para executar essa tarefa sob demanda, sem a necessidade de manter um servidor dedicado exclusivamente para essa operação.

Por outro lado, funcionalidades que dependem de controle constante de estoque, atualização de informações compartilhadas ou coordenação de todo o transporte precisariam de uma estrutura complementar para garantir a consistência dos dados.

## 7. Evidências

Os registros dos testes realizados estão disponíveis na pasta evidencias.

O documento evidencias-testes.pdf reúne capturas de tela da implementação e dos experimentos, incluindo:

- Primeira e segunda invocações;
- Execuções realizadas pelo AWS Lambda;
- Chamadas HTTP utilizando a Function URL;
- Teste de timeout com erro;
- Nova execução após o aumento do limite de tempo.

## 8. Utilização de Inteligência Artificial

## 8. Utilização de Inteligência Artificial

Durante o desenvolvimento da atividade, utilizei o ChatGPT como ferramenta de apoio.

A ferramenta foi utilizada para esclarecer dúvidas sobre AWS Lambda e Serverless, auxiliar na construção e compreensão do código Python, orientar a configuração da função na AWS e ajudar na organização do README.

As sugestões e explicações foram analisadas antes de serem aplicadas. Para validar a implementação, executei a função diretamente na AWS Lambda, realizei chamadas pela Function URL e conferi os resultados apresentados nas respostas e nos registros do CloudWatch. Também testei o comportamento do contador global e a situação de timeout, verificando se os resultados correspondiam ao esperado.

A utilização da ferramenta serviu como apoio ao aprendizado e ao desenvolvimento. A implementação, os testes e a validação dos resultados foram realizados individualmente por mim.
