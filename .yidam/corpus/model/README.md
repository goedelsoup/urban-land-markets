# Model

A model is an analytical or computational method that makes a market or supply pathway computable: the bid-rent model, the hedonic price function, the developer's pro forma. Each carries a `parameters:` list, one entry per parameter with its unit and its standing written into `basis`, so that city-engine can read what a model needs and how well each value is known. Why parameters are a list and not typed properties is recorded in [structured-parameters](../../decisions/structured-parameters.yml). A model is a tool for reasoning; its output is never evidence.

Class definition: [`model.ont.yml`](../model.ont.yml).
