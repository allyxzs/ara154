<p align="center"><img src="assets/demo.gif" alt="ARA 154 Inglês Essencial em ação" width="880"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 154" width="96"></p>

# ARA 154 · Inglês Essencial

> **As primeiras frases que salvam a viagem — sem sair da sua máquina.**

Agente local e privado da família ARA (Fundamentos & Aprendizado) com as
primeiras frases e o vocabulário de sobrevivência em inglês: cumprimentos,
aeroporto, hotel, restaurante, transporte e emergência. Cada frase traz a
tradução, uma pronúncia aproximada pensada para brasileiros e uma dica curta
de uso. Flashcards para memorizar, quiz de viagem corrigido na hora e um
plano de estudo de 7 dias — tudo offline, só com a biblioteca padrão do Python.

![Interface do ARA 154](assets/print.png)

## O que ele faz

- **24 frases curadas** em 6 categorias (4 por categoria), com nível 1–2.
- **Flashcards** na interface web: veja a frase, tente lembrar, vire o cartão.
- **Quiz de viagem** determinístico com 4 opções por pergunta; a correção
  devolve placar, percentual, nível (“pronto para viajar”, “quase lá”…) e os
  ids para revisar.
- **Plano de estudo** configurável (dias × minutos) com revisão espaçada.
- **Busca** sem acento em inglês/português e filtro por categoria.
- **Gráfico SVG** gerado pelo próprio código, byte a byte determinístico.

![Frases por categoria](assets/grafico.svg)

## Exemplo conferido (demo)

`./bin/ara154 demo` roda offline com dados fixos (data de referência
2026-12-16). Trecho real da saída:

```json
{
  "agente": "ara154",
  "total_frases": 24,
  "categorias": {
    "cumprimentos": 4,
    "aeroporto": 4,
    "hotel": 4,
    "restaurante": 4,
    "transporte": 4,
    "emergência": 4
  },
  "resultado_exemplo": {
    "acertos": 7,
    "total": 8,
    "percentual": 88,
    "nivel": "pronto para viajar",
    "revisar": [
      22
    ]
  }
}
```

## Como rodar

Requer Python 3.10+ (zero dependências).

```sh
./bin/ara154 demo                                   # demonstração offline
./bin/ara154 frases --categoria aeroporto           # frases de uma categoria
./bin/ara154 frases --busca farmacia                # busca sem acento
./bin/ara154 quiz exemplo/quiz-exemplo.json         # corrige o quiz do exemplo
./bin/ara154 plano --dias 7 --minutos 15            # plano de estudo
./bin/ara154 grafico assets/grafico.svg             # regenera o gráfico
./bin/ara154 serve                                  # web em http://127.0.0.1:1540
make check                                          # testes + gráfico + demo + quiz
```

O arquivo do quiz é um JSON simples: `{"respostas": {"1": "Olá, bom dia!"}}`
(id da frase → texto da opção, ou índice 0–3 da opção).

## API local

Servidor apenas em `127.0.0.1:1540`:

| Rota | Descrição |
|---|---|
| `GET /` | interface web (flashcards + quiz) |
| `GET /api/health` | `{"ok": true, "agente": "ara154", "porta": 1540}` |
| `GET /api/demo` | frases, quiz, resultado de exemplo e plano |
| `GET /api/frases` | as 24 frases |
| `POST /api/quiz` | `{"respostas": {...}}` → placar e revisão |

## Testes

```sh
python3 -m unittest discover -s tests -v
```

Cobrem o núcleo (busca, quiz determinístico, correção, plano), a demo e o
gráfico byte a byte, o exemplo do repositório e o servidor
(health/demo/página/POST) em porta efêmera.

## Privacidade

Local e privado por desenho: sem rede externa, sem CDN, sem telemetria, sem
conta. O servidor escuta só em `127.0.0.1` e nenhum dado de estudo sai da
máquina. As pronúncias são aproximações para ajudar a ser entendido — não
substituem um curso nem a escuta de falantes nativos.

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
