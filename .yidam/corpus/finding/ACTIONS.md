# Finding — actions

- `yidam query 'market-response <-supports- finding'` — findings for a pathway
- `yidam query 'finding -measures-> market-measure'` — the statistic a finding is stated in
- `yidam query 'finding -observed-in-> jurisdiction'` — where it was observed
- Transition: a finding held as `inference` rises to `verified` when its paper is catalogued in `.yidam/catalog/` through the `scholarly` pack
- Calculator (declared, not built): `price-rebase` — restates a finding's price in another price-year
