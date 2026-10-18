# Market Response — actions

- `yidam query 'market-response <-supports- finding'` — the findings for a pathway
- `yidam query 'market-response <-contradicts- finding'` — the findings against it; a contested pathway with none is a gap
- `yidam query 'market-driver -drives-> market-response -changes-> market-measure'` — from a condition of place to the statistic it moves
- Transition: `standing` moves from `open` to `inference` when findings on both sides are held, and to `verified` only when its supporting findings are catalogued
- Calculator (declared, not built): `evidence-balance` — for/against counts and the spread of effect estimates per pathway
