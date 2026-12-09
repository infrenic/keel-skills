# Market sizing model template

## Evidence grades

| Grade | Meaning | Examples |
|---|---|---|
| A | Primary data or official statistics, recent (within ~3 years) | National statistics office business counts, our own billing data, public company filings |
| B | Credible secondary source with a disclosed method | Industry association reports, publicly quoted analyst figures with definitions |
| C | Reasoned estimate from related data | Share of firms using a tool inferred from a survey of a different but similar population |
| D | Guess or unsupported assumption | "Most companies will want this" |

Any C or D input that changes the result by more than about 20% when moved to its low or high value must appear in the weak-assumptions list.

## Inputs table

| # | Input | Segment | Low | Base | High | Unit | Source or reasoning | Grade |
|---|---|---|---|---|---|---|---|---|
| 1 | Organisations matching ICP | <segment> | | | | count | <URL, filters, date> | |
| 2 | Annual revenue per customer | <segment> | | | | currency / year | <pricing page, ACV from billing> | |
| 3 | Share in served geographies | | | | | % | | |
| 4 | Share the product fits today | | | | | % | | |
| 5 | Obtainable share in <N> years | | | | | % | <capacity calc, comparables> | |

## Bottom-up arithmetic (show per segment, then sum)

```
TAM = Σ segments ( potential customers worldwide × annual revenue per customer )
SAM = Σ segments ( customers in served geographies × product-fit share × annual revenue per customer )
SOM = min( SAM × obtainable share ,  sales-capacity revenue in year N )

Sales-capacity revenue in year N =
    (quota-carrying reps × deals per rep per year × average contract value)
  + (self-serve sign-ups × paid conversion × average annual revenue)
  (state hiring plan and ramp assumptions)
```

## Top-down sources table

| # | Publisher | Title | Year of data | Figure | Currency | Geography | Category definition | Projection? | URL | Accessed |
|---|---|---|---|---|---|---|---|---|---|---|

Narrowing steps (each with a source or labelled reasoning):

```
Published category spend               <figure>  [source #]
× share matching our definition        <%>       [source or reasoning]
× served geographies                   <%>
= Top-down SAM                         <figure>
```

## Sensitivity table

| Case | Customers | Revenue per customer | Served share | Obtainable share | TAM | SAM | SOM |
|---|---|---|---|---|---|---|---|
| Low | | | | | | | |
| Base | | | | | | | |
| High | | | | | | | |

One-at-a-time drivers: for each input, the change in SOM when moved from base to low and to high. List the top three.

## Investor-ready summary template

```
Market: <one-line definition: buyer, problem, geography>

TAM  <currency><figure> (range <low>–<high>)   <one-line basis>
SAM  <currency><figure> (range)                <filters applied>
SOM  <currency><figure> by <year> (range)      <capacity- or traction-based logic>

Method: bottom-up from <N> <customer type> × <annual price>; cross-checked against <source>.
Why we believe the SOM: <traction or capacity evidence>.
Key assumption to watch: <the input that moves the result most> (evidence grade <X>).
Sources: <2 to 4 short citations>
```

Keep it on one slide. Do not show TAM without SAM and SOM; do not show figures without year and currency.
