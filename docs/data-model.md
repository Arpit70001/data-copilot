# Data Model

```mermaid
erDiagram
    customers ||--o{ orders : places
    customers ||--o{ tickets : raises
    orders ||--|{ order_items : contains
    orders ||--o{ returns : has
    products ||--o{ order_items : appears_in
    products ||--o{ returns : returned_as
```

## Grain

| Table | One row means |
|---|---|
| sales.orders | One order |
| sales.order_items | One product in an order |
| sales.returns | One returned item |
| core.customers | One version of a customer |
| core.products | One product |
| support.tickets | One ticket |
| finance.revenue_target | One region and month |
| hr.salaries | One employee and month (restricted) |
