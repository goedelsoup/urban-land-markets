# Parameter

A parameter is one quantity a model takes as given: the bid-rent model's commuting cost, the hedonic coefficient on a characteristic, the pro forma's finance rate. Each node holds the value a source states, in the source's unit and with its stated spread, and says how that value was arrived at. A parameter no source has yet given a value is held with `distribution: unset` and `basis: unset`, so the gap is queryable rather than hidden. A band a source prescribes, such as a planning guidance range, is held as `stated-range` with `lower` and `upper` and no `value`; why is recorded in [parameter-stated-range](../../decisions/parameter-stated-range.yml). A finding that estimates a parameter is linked by `estimated-by`, not copied. Why parameters are nodes and not a list on the model is recorded in [parameter-class](../../decisions/parameter-class.yml).

Class definition: [`parameter.ont.yml`](../parameter.ont.yml).
