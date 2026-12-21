# Practitioner platform: M1 UX/UI design specification (Clientes excerpt)

- **Status:** accepted by the product owner on 2026-12-15.

## S3 Clientes (FR-roster-001 to 005)
```
Clientes                               [Convidar cliente]
[Pesquisar por nome ]  Filtros: [Todos] [Novos] [Inativos] [Não lidas]
Nome        Último registo   Dias registados (7 d)   Mensagens   Ligado desde
Ana S.      ontem            6 de 7                  ● 1         12/10/2026
```
- Row: the whole row opens S4. A dot and a count mark unread messages. "Dias registados" is shown as "6 de 7" and not as a percentage or a color.
- Sorting: by name by default. Clicking a column header sorts. No traffic-light colors or "em risco" labels.
- "Inativos": no log in the last 7 days. "Novos": connected within the last 7 days.
- Empty roster: "Ainda não tem clientes ligados." with the button **Convidar cliente**.
- No match: "Nenhum cliente corresponde à pesquisa." with **Limpar pesquisa**.
- Link at the bottom: **Ligações terminadas** (S7).
- Phone width: each row becomes a card with the name, last log and unread count.

