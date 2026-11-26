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

## 6. Respostas às questões da atividade

### 1. Por que a primeira invocação demorou mais que a segunda? O que acontece na fase de Init?

Na primeira invocação, a AWS precisou preparar o ambiente para executar a função. Essa etapa é chamada de Init e envolve a inicialização do ambiente e o carregamento do código.

No meu teste, o CloudWatch registrou 80,91 ms de inicialização e 2,10 ms de execução da função. Na segunda invocação registrada, não houve um novo Init Duration, e o tempo de execução foi de 36,81 ms.

Isso indica que a AWS provavelmente reaproveitou um ambiente que já estava inicializado. Por isso, não precisou repetir toda a etapa de inicialização. Esse reaproveitamento pode acontecer entre chamadas, mas não é garantido.

### 2. O que o campo invocacaoNesteAmbiente mostrou com e sem --warm-containers? O que isso diz sobre guardar estado numa variável global da função?

Na implementação, utilizei uma variável global chamada contador_invocacoes, que aumenta a cada execução da função. Durante os testes, observei valores como 1, 3, 4 e 7, mostrando que o valor foi mantido em algumas chamadas.

Isso acontece porque, quando a AWS reaproveita o mesmo ambiente de execução, as variáveis globais podem continuar com seus valores anteriores. Porém, se um novo ambiente for criado, essas variáveis serão inicializadas novamente.

Não realizei uma comparação local com e sem a opção --warm-containers, pois desenvolvi e executei a atividade diretamente na AWS Lambda, sem utilizar o AWS SAM. Portanto, não tenho resultados desse experimento específico para comparar.

Com isso, entendi que uma variável global pode manter informações temporariamente durante o reaproveitamento de um ambiente, mas não deve ser utilizada para armazenar dados que precisam ser permanentes ou compartilhados entre diferentes ambientes.

### 3. O que aconteceu com demorar = true? Qual é o tempo máximo de uma execução no Lambda, e o que fazer com um trabalho mais longo?

Utilizei a opção demorar = true para simular uma operação que leva cinco segundos.

Primeiro, configurei o timeout da função para três segundos. Como a operação demorava mais do que o limite configurado, a execução foi interrompida e retornou um erro.

Depois, aumentei o timeout para dez segundos e realizei o teste novamente. Dessa vez, a função conseguiu concluir o processamento e gerar a guia.

O tempo máximo de execução de uma função AWS Lambda é de 15 minutos. Para trabalhos que precisam de mais tempo, uma alternativa é utilizar processamento assíncrono, filas SQS ou AWS Step Functions, dividindo o trabalho em etapas menores ou executando-o de forma desacoplada.

### 4. Com os preços de us-east-1 da aula (US$ 0,20 por milhão de requisições e US$ 0,0000166667 por GB-s), quanto custa um milhão de execuções desta função com 128 MB e 100 ms? Mostrem a conta.

Para calcular o custo, considerei um milhão de execuções, com 128 MB de memória e 100 ms de duração média.

Primeiro, converti os valores:

128 MB = 0,125 GB

100 ms = 0,1 segundo

Depois, calculei o consumo de processamento:

1.000.000 × 0,125 × 0,1 = 12.500 GB-s

Multiplicando pelo preço informado na atividade:

12.500 × US$ 0,0000166667 = aproximadamente US$ 0,21

O custo das requisições fica:

1.000.000 × US$ 0,20 / 1.000.000 = US$ 0,20

Somando os dois valores:

US$ 0,21 + US$ 0,20 = **aproximadamente US$ 0,41.**

Esse é o custo estimado considerando apenas as requisições e o processamento da função, sem incluir possíveis cobranças adicionais de outros serviços ou considerar a franquia gratuita da AWS.

### 5. Em que parte do Rota Vital uma função assim faria sentido, e em qual não faria?

Acredito que essa função faria sentido depois que uma solicitação de hemocomponentes fosse aprovada. O sistema poderia enviar os dados da solicitação para a Lambda, que ficaria responsável por gerar uma guia de transporte com a origem, o destino e os hemocomponentes envolvidos.

Esse tipo de tarefa combina com Serverless porque é executado quando necessário, sem precisar manter um servidor dedicado exclusivamente a essa operação.

Por outro lado, não utilizaria uma função isolada para controlar o estoque ou gerenciar todo o transporte dos hemocomponentes. Essas atividades precisam de informações atualizadas e consistentes, além de uma estrutura que mantenha os dados do sistema. A Lambda poderia participar desse processo, mas não substituiria toda essa estrutura.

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
