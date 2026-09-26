# GradFare Support Center

The public help site at support.gradfare.com: support tickets, the knowledge base and system status. It is one static page, `index.html`.

## Editing knowledge base articles

Articles are kept in `kb_content.py` (category, id, question, search keywords, HTML answer). Don't edit the knowledge base section of `index.html` by hand. Instead:

```bash
python build_kb.py
```

This regenerates the categories, article counts, articles and search index in `index.html`. Every article must describe how app.gradfare.com works today, so update the article whenever a feature changes.

Link to an article with `https://support.gradfare.com/#a-<id>`, for example `#a-wallet`. `#kb`, `#status` and `#ticket` open a tab.

## Response times

The "Response Times" card follows Exhibit 2 of the VCCS proposal (Sev 1: 15 min, 24/7, fix within 2 h; Sev 2: 1 h, fix within 8 h; Sev 3: 2 h, 7 days a week, fix next business day). Change it only together with the contract.

## System status

The Status tab checks `https://app.gradfare.com/health` from the visitor's browser every minute. To post an incident or planned maintenance, add an entry to `NOTICES` near the top of the status script in `index.html`:

```js
const NOTICES = [
  {date:'2026-10-05', title:'Planned maintenance 1–2 AM ET', body:'Brief interruption expected.', affects:['app'], level:'degraded'},
];
```

Set `resolved:true` once it's over. Remove old notices after 90 days.

## Tickets

The ticket form posts to FormSubmit, which delivers to support@gradfare.com. If sending fails, the page asks the visitor to email the ticket instead and does not show a false "submitted" message.
