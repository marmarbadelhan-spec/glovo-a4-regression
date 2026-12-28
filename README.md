\# Glovo A4 Regression Testing



\## Project Description



This project contains four automated regression checks for selected Glovo ordering business rules.



The project uses a local educational mock and synthetic test data. It does not connect to the real Glovo application.



\## Requirements



\- Python 3.14.11

\- pytest 9.2.0



\## Installation



```bash

python -m pip install -r requirements.txt

```



\## Run Tests



```bash

python -m pytest -v

```



\## Automated Test Cases



\- TC-01: Final price calculation

\- TC-02: Discount minimum order boundary

\- TC-04: Unknown payment status

\- TC-07: Retry after confirmed failed payment

