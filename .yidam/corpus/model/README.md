# Model

A model is an analytical or computational method that makes a market or supply pathway computable: the bid-rent model, the hedonic price function, the developer's pro forma. Its parameters are nodes of the [parameter](../parameter/README.md) class, each linked to it by `parameter-of`; the model's `formulation` is the prose of record for how they combine. Why they moved off the model is recorded in [parameter-class](../../decisions/parameter-class.yml). A model is a tool for reasoning; its output is never evidence.

Class definition: [`model.ont.yml`](../model.ont.yml).
