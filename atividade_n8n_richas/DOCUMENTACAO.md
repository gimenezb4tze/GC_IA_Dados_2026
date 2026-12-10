# Convite-auto: o convite de formatura que não aceita "depois eu vejo"

> Mini projeto de automação com **n8n + Python**, feito para a atividade de automação da trilha de IA e Dados.
> Autor: **Nick** · Dezembro de 2026

---

## 1. Contexto

O professor, dono desta atividade, vinha me **cobrando um convite para a minha formatura**.

A atividade pedia: *criar um fluxo de automação que resolva um problema seu, documentar, validar a lógica e aplicar em produção.*

Problema encontrado, atividade resolvida: juntei o útil ao agradável.

## 2. O problema

| Versão real | Versão técnica |
|---|---|
| O professor cobrou o convite (e eu não ia mandar um "você está convidado" qualquer). | Preciso entregar um convite **criativo** e **lembrar o destinatário todos os dias** até a data da formatura. |
| Mandar um e-mail por dia, na mão, até 15/12/2026? Eu ia esquecer. | Tarefa **repetitiva e esquecível**: ótima candidata a automação. |

## 3. A solução

O projeto tem duas partes que trabalham juntas:

1. **O convite (site):** uma página de animação, publicada no GitHub Pages.
   Um símbolo em pixel art vermelho é **desenhado traço a traço** e, logo depois, um personagem **surge no centro** dele.
   Link: <https://gimenezb4tze.github.io/atividade_n8n_richas/>
2. **A automação (n8n):** todos os dias, em horário fixo, um e-mail em preto e vermelho com o texto **"abra ritual"** e um botão **"ritual"** leva o professor até o convite. Depois da data da formatura, os envios param sozinhos.

A contagem regressiva fica no próprio site, por isso o e-mail é propositalmente mínimo: ele só leva até a página.

## 4. Visão geral do fluxo

```mermaid
flowchart LR
    A["Schedule Trigger<br/>todo dia"] --> B["Code in Python<br/>calcula dias e monta o e-mail"]
    B --> C{"If<br/>enviar = true?"}
    C -- sim --> D["Send an Email<br/>SMTP (Gmail)"]
    C -- não --> E["Fim<br/>a formatura já passou"]
```

| Nó | O que faz |
|---|---|
| **Schedule Trigger** | Dispara todo dia às **[HH:MM]**, no fuso `America/Sao_Paulo`. Entrega a data atual (`timestamp`) para o próximo nó. |
| **Code in Python** | Calcula quantos dias faltam para 15/12/2026, escolhe o assunto do e-mail, monta o HTML e define se deve enviar (`enviar`). |
| **If** | Só deixa passar se `enviar` for verdadeiro, ou seja, se a formatura ainda não passou. |
| **Send an Email** | Envia o e-mail em HTML por SMTP (Gmail, porta 465, SSL/TLS, senha de app). |

## 5. Como cada parte funciona

### 5.1 O convite (site)

- O desenho é criado em **Python (Turtle)** por uma classe que anda e **grava cada traço** (cor, espessura e pontos) em um arquivo **JSON**.
- A página em **HTML/JavaScript** lê o JSON e **redesenha os traços num `<canvas>`**, na ordem em que foram feitos. Assim o "processo" de desenhar aparece na tela, como no Turtle.
- Em seguida, o personagem em pixel art é revelado no centro do símbolo.
- A contagem regressiva é calculada no navegador, então o número está sempre correto, qualquer que seja o dia em que o convite for aberto.

### 5.2 O e-mail

- Fundo **preto** e destaque em **vermelho**, combinando com o símbolo do convite.
- Corpo com o texto **"abra ritual"** e um botão **"ritual"** que abre o site.
- Assunto muda conforme o momento:

| Situação | Assunto |
|---|---|
| Faltam 2 dias ou mais | *Oiee, lembra do que pediu?* |
| Falta 1 dia | *Amanha é o dia!!!* |
| Dia da formatura | *Hoje é o dia!!!* |

### 5.3 A lógica de datas (e por que não usei `datetime`)

O nó de Python do n8n **bloqueia todos os `import`** (a mensagem de erro é *"Allowed stdlib modules: none"*), então não dá para usar `datetime` nem `math`.

A solução foi calcular os dias **sem bibliotecas**:

- a data de hoje vem do `timestamp` entregue pelo Schedule Trigger (já no fuso do workflow);
- uma função converte qualquer data (ano, mês, dia) em "dias desde 01/01/1970", usando o algoritmo clássico do calendário gregoriano;
- a diferença entre a data da formatura e a de hoje dá os dias restantes.

```python
timestamp = _items[0]["json"]["timestamp"]   # ex.: 2026-11-28T15:54:22.325-03:00
ano, mes, dia = int(timestamp[0:4]), int(timestamp[5:7]), int(timestamp[8:10])
dias = dias_desde_epoca(*DATA_FORMATURA) - dias_desde_epoca(ano, mes, dia)
```

O campo `enviar` vale `dias >= 0`, e é ele que faz o fluxo parar de enviar depois da formatura.

## 6. Validação

### 6.1 Teste da lógica (simulação de datas)

Rodei o código do nó simulando o `timestamp` de diferentes dias:

| Data simulada | Dias restantes | Assunto | Envia? |
|---|---|---|---|
| 28/11/2026 | 17 | Oiee, lembra do que pediu? | Sim |
| 14/12/2026 | 1 | Amanha é o dia!!! | Sim |
| 15/12/2026 | 0 | Hoje é o dia!!! | Sim |
| 16/12/2026 | -1 | (não aplicável) | **Não** (o If bloqueia) |

A função de cálculo de dias também foi comparada com o módulo `datetime` do Python em milhares de datas aleatórias, incluindo anos bissextos, sem nenhuma divergência.

### 6.2 Teste real

- Execução manual no n8n (*Execute workflow*) com o destinatário sendo eu mesma: **e-mail recebido**, com o botão abrindo o site corretamente.
- Execuções automáticas pelo agendamento: **[conferir na aba Executions: status Success]**.

### 6.3 Evidências

> Coloque os prints na pasta `prints/` e ajuste os nomes abaixo.

![Fluxo no n8n](prints/fluxo.png)

![Aba Executions com execuções em Success](prints/executions.png)

![E-mail recebido](prints/email.png)

## 7. Em produção

O fluxo foi publicado na **instância de n8n hospedada da atividade**, um servidor que fica ligado o tempo todo, com disparo diário às **[HH:MM]**.

Rodar no meu computador não seria "produção": o e-mail só sairia com a máquina ligada e o n8n aberto na hora do disparo.

## 8. Como reproduzir

1. Importar `n8n/fluxo_convite.json` no n8n (*Create workflow → ⋯ → Import from file*).
2. Criar a **credencial SMTP** (por exemplo, Gmail: `smtp.gmail.com`, porta `465`, SSL/TLS ligado, **senha de app**) e selecioná-la no nó *Send an Email*.
3. Nas configurações do workflow, definir o **Timezone** como `America/Sao_Paulo`.
4. No nó Code, ajustar `DESTINATARIO`, `DATA_FORMATURA` e `LINK`.
5. Testar com **Execute workflow** e, se estiver tudo certo, **publicar** o workflow.

## 9. Segurança e privacidade

- O repositório é público, então o JSON do fluxo foi exportado **sem credenciais** e com os e-mails trocados por placeholders (`destinatario@exemplo.com`).
- A senha de app do Gmail fica **somente** no gerenciador de credenciais do n8n.
- O site é público para quem tiver o link e não contém dados pessoais além do convite.

## 10. Limitações e próximos passos

- Depende de o servidor do n8n estar no ar no horário do disparo.
- O envio usa uma conta Gmail com senha de app; um serviço de e-mail transacional seria mais robusto.
- Ideias para evoluir: avisar por e-mail se o fluxo falhar (*Error Workflow*), variar o texto do e-mail a cada dia e registrar se o professor abriu o convite.

## 11. Tecnologias

**n8n** (Schedule Trigger, Code, If, Send Email) · **Python** (Turtle e nó Code) · **HTML/CSS/JavaScript** (canvas) · **GitHub Pages** · **SMTP (Gmail)**

## 12. Estrutura do repositório

```
├── docs/            # site do convite (HTML, JSON do desenho e do personagem)
├── desenho/         # scripts Python que geram o desenho (Turtle)
├── n8n/
│   ├── fluxo_convite.json   # fluxo exportado do n8n
│   └── codigo_n8n.py        # código do nó "Code in Python"
├── prints/          # evidências (fluxo, execuções, e-mail)
└── DOCUMENTACAO.md
```
