# Practitioner platform: M1 UX/UI design specification

- **Status:** accepted by the product owner on 2026-12-15 (not yet tested with practitioners). Written from the SRS and direction document only. It has not been shown to practitioners, and it has no mockups. Layouts are described in words and ASCII sketches.
- **Requirements:** [SRS](../requirements/srs.md). `DR-` IDs below are added to the SRS design requirements.
- **Copy:** European Portuguese, drafted by an AI model. A native pt-PT reader must review all of it (NFR-i18n-001, AC-013).
- **Visual style:** not decided. It is chosen in `setup` with the component library. The spec fixes structure, states and behavior, not colors or type.

## 1. Intent and scope
**User task:** a practitioner opens the product, sees who needs them, opens a client, understands what changed, and replies. They also invite new clients.

**Daily loop in M1:** Hoje, then a client, then reply or leave. It must take a few minutes (direction §4).

**In M1:** sign-in, registration and password reset; Hoje; Clientes with invitations; the client record (header, timeline, trends, context); the message thread; ended connections.
**Not in M1:** Planos, Biblioteca, notes, plans, check-ins, calendar, AI. Their navigation entries do not appear. No disabled placeholders.
**Non-goals:** dashboards, scores, risk badges, presence, typing indicators and read receipts (FR-record-006, FR-msg-006).

## 2. Flow and screens
Navigation: a top bar on desktop and a bottom bar on phone width, with two destinations, **Hoje** and **Clientes**, plus a profile menu (**Sair**). The first screen after sign-in is Hoje.

| # | Screen | Reached from | Leads to |
| --- | --- | --- | --- |
| S1 | Entrar / Criar conta / Recuperar palavra-passe | Direct URL, session expiry | Hoje |
| S2 | Hoje | Navigation | S4, S5 |
| S3 | Clientes (roster) | Navigation | S4, S6 (invite), S7 (ended) |
| S4 | Ficha do cliente (record) | S2, S3 | S5, S8 (end connection) |
| S5 | Conversa (message thread) | S4, S2 | S4 |
| S6 | Convidar cliente (dialog) | S3, empty states | S3 |
| S7 | Ligações terminadas | S3 | back |
| S8 | Terminar ligação (confirmation) | S4 | S3 |

Test-data banner (all screens, while the stub is the source, FR-cdata-003): a fixed strip at the top, "Dados de teste. Estes clientes não são reais."

## 3. Screen detail

### S1 Sign-in, registration, reset (FR-acct-001, 003)
- Fields: **E-mail**, **Palavra-passe**. Buttons: **Entrar**, link **Criar conta**, link **Esqueci-me da palavra-passe**.
- Registration adds **Nome** and a confirmation of the password rules. No client data is reachable before sign-in.
- Wrong credentials: "E-mail ou palavra-passe incorretos." It never says which one.
- Reset request: "Se este e-mail estiver registado, enviámos uma ligação para repor a palavra-passe." The same text appears for any e-mail. An expired or used reset link: "Esta ligação expirou ou já foi usada. Peça uma nova."
- Too many attempts: "Demasiadas tentativas. Tente novamente dentro de alguns minutos."

### S2 Hoje (FR-hoje-001, 002)
A single list, newest first, not dashboards.
```
Hoje
 ● Mensagem nova   Ana S.      há 3 h        [Abrir conversa]
 ● Novo cliente    Rui P.      ligou-se hoje [Abrir ficha]
```
- Items: unread messages and new clients (connected within 7 days, DEC-004). An item disappears when the thread is read, or when the client record is opened for a new client.
- Empty: "Tudo em dia. Não há nada a precisar da sua atenção." No widgets.
- Loading: a skeleton of three rows. Error: "Não foi possível carregar. Tentar novamente".

### S3 Clientes (FR-roster-001 to 005)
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

### S6 Convidar cliente (FR-conn-001 to 003)
- A dialog creates an invitation on open. It shows the **ligação** (link) and the **código** (short code), each with a **Copiar** button, and "Expira a dd/mm/aaaa" (14 days).
- Below, "Convites pendentes": each with the creation date, expiry and **Revogar**. Revoking asks nothing more, and the row shows "Revogado".
- A pending invitation shows no information about a person (FR-conn-004).
- Refused (client already has a practitioner): a notice in Hoje and Clientes, "O convite de {data} não foi aceite: o cliente já tem um profissional ligado." It shows no client name.

### S4 Ficha do cliente (FR-record-001 to 009)
```
< Clientes   Ana S.                          [Mensagem] [Terminar ligação]
Ligada desde 12/10/2026 · Registou 6 de 7 dias (7 d) · 22 de 28 dias (28 d)
Dados atualizados há 12 min
[Visão geral] [Contexto]
Filtro: [Tudo] [Registos] [Mensagens]
-- Timeline --------------------------------------------------------
Hoje      Registo   1 840 kcal de 2 000 kcal       [Ver alimentos]
          Mensagem  Ana: "Posso trocar o jantar?"
Ontem     Registo   Sem registos
-- Tendências ------------------------------------------------------
[4 semanas] [12 semanas]   Peso · Ingestão vs objetivo · Dias registados
```
- Header: name, connection date, days logged (7 and 28), last-updated time, and the two actions. The only primary action is **Mensagem**. **Terminar ligação** is secondary and lives in a menu on phone width.
- **Visão geral** is the default view: the timeline above, trends below. **Contexto** holds the practitioner's free-text block (goals, allergies, preferences, history), with **Guardar**. Next to the field: "Só o profissional vê este texto." Autosave is not used. Unsaved changes prompt before leaving.
- The record shows no scores and no risk labels.
- **Timeline day, logged:** "{kcal} kcal de {objetivo} kcal", with **Ver alimentos** opening a panel listing foods and portions. If the client has no target that day: "{kcal} kcal, sem objetivo definido". Macros appear in the panel if the source provides them (open question 1).
- **Timeline day, not logged:** "Sem registos". It is neutral text, not red and not a zero.
- **Days with a gap:** consecutive empty days collapse to "Sem registos de 14/10 a 19/10".
- **Trends:** three plain charts, each with a text table alternative.
  - *Peso:* line, with a point per entry. Missing weight shows "Sem registos de peso" and no line.
  - *Ingestão vs objetivo:* daily bars with the target as a line. Days with no log are gaps, not zero bars.
  - *Dias registados:* count per week.
  - The 4 and 12 week switch applies to all three.
- **Stale or unavailable source:** a notice below the header: "Não foi possível obter dados novos. Mostramos os dados de {data e hora}." The timeline stays visible. Foods that cannot be fetched: "Detalhe indisponível. Tentar novamente".
- **Denied or not connected:** the same page as "not found": "Cliente não encontrado." (FR-acct-002).

### S5 Conversa (FR-msg-001 to 007)
A panel opened from the record or Hoje. On desktop, a right-hand panel beside the record. On phone width, a full screen.
- Messages in date order, with sender and time. The composer has a text field and **Enviar**, with Enter to send and Shift+Enter for a new line.
- A message you sent shows **A enviar…**, then nothing once delivered, or "Não enviada. **Tentar novamente**" on failure. A retry never creates a second copy.
- Empty thread: "Ainda não há mensagens. Escreva a primeira."
- Too long: "A mensagem é demasiado longa ({n}/{máx})." and the text stays in the field.
- A message from the client arrives with a polite announcement for screen readers, and marks the thread unread until it is open.
- No "a escrever…", no "visto", no online status.
- Email alerts are separate (FR-msg-005) and never contain the message text.

### S8 Terminar ligação (FR-conn-007)
One confirmation dialog:
"Terminar a ligação com Ana S.? Deixa de ver os dados e as mensagens da cliente, que serão apagados. O seu texto de contexto e as mensagens que enviou ficam guardados." Buttons: **Cancelar**, **Terminar ligação**. After confirming, the user returns to Clientes with "Ligação terminada."
If the client ends it, the roster shows nothing about it except an entry in S7. Open pages for that client show "A ligação terminou." and offer **Voltar a Clientes**.

### S7 Ligações terminadas (FR-roster-005)
A list: "Cliente anterior · ligado de {data} a {data}", with the context block opened read-only. It shows no name and no client data. Empty: "Não tem ligações terminadas."
**Known limit:** with the name gone, the context text is the only way to tell former clients apart. Practitioners who leave no context cannot identify an entry. Raised as open question 2.

## 4. Content and data
- All copy is in the message catalogs. Dates dd/mm/aaaa, times 24-hour, numbers with a space as thousands separator and a comma as decimal (1 840; 72,5 kg).
- Names can be long: truncate with an ellipsis in lists, wrap in headers.
- Required data per screen comes from the [boundary contract](../api/client-data-boundary.md) projections.

## 5. Components, tokens and assets
No design system exists. `setup` selects the component library and tokens. Needed components: form field, button (primary, secondary, destructive), top and bottom navigation, list row and card, filter chips, dialog, side panel, toast notice, banner, tabs, skeleton, line and bar chart with table alternative, message bubble, composer, copy-to-clipboard button. No icon is needed beyond a few standard ones, and no images.

## 6. Responsive, platform and theme
- Breakpoints (proposed): below 768 px one column, bottom navigation, thread full screen. 768–1199 px one column with a slide-over thread. 1200 px and above the record and thread side by side.
- Desktop-first. Every M1 function works at 360 px with no horizontal scroll of the main content (NFR-resp-001). Tables become cards.
- Light theme only. Locale: pt-PT only.

## 7. Accessibility (NFR-a11y-001, WCAG 2.1 AA)
- Semantic landmarks and one `h1` per screen. Visible focus on every control. Full keyboard path: skip link, navigation, filters, rows, dialogs (focus trapped, Escape closes, focus returns).
- The roster is a real table on desktop. Unread state has a text label, not only a dot. No meaning is carried by color alone, so "Sem registos" is text.
- Charts have a table alternative and a text summary. New messages and send failures are announced through a polite live region.
- Form errors are linked to their fields.

## 8. Interaction and motion
- Validate on submit, and on blur for e-mail format. Confirmation only for ending a connection. No undo in M1, except that a revoked invitation can be replaced by a new one.
- Loading shows skeletons after 300 ms, never a full-screen spinner. Motion respects `prefers-reduced-motion`. Only the panel slide and the skeleton animate.

## 9. Acceptance and design QA
Design QA at 1280 px and 360 px against each screen above: states present (empty, loading, error, denied, stale), copy as written, keyboard path, screen-reader pass for S2, S4 and S5, and the test-data banner on every screen. The result feeds AC-013. Design requirements added to the SRS:

| ID | Requirement |
| --- | --- |
| DR-hoje-001 | Hoje is a plain list with an empty state. No widgets or counts of everything (FR-hoje-001, 002) |
| DR-roster-001 | The roster shows days logged as "n de 7" with no color grading or risk label (FR-roster-001, FR-record-006) |
| DR-record-001 | A day without logs reads "Sem registos", neutral, and is never shown as zero or failure (FR-record-003) |
| DR-record-002 | Stale or unavailable data shows a notice with the time of the last data, and the page stays visible (FR-record-009) |
| DR-conn-001 | Ending a connection uses one dialog that states what is deleted and what is kept (FR-conn-007, FR-conn-009) |
| DR-msg-001 | The thread shows no presence, typing or read indicators (FR-msg-006) |
| DR-all-001 | The test-data banner appears on every screen while the stub is the source (FR-cdata-003) |

## 10. Open questions and revision
1. Which intake figures does the source provide (energy only, or macros too)? The spec assumes energy first and macros in the food panel if they exist. Owner: product owner, with the client-app owner.
2. Former clients cannot be named, so entries in S7 may be indistinguishable. Accept, or show the connection dates and the first line of the context block? Owner: product owner.
3. Phone width bottom navigation versus a top bar: to confirm in the first walkthrough.
4. Copy: pt-PT review.

All of this should be put in front of the friendly nutritionists as a clickable prototype before the first screens are built. Revision: this document at the commit where it is first committed. It has no tool file.
