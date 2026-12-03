# PCI DSS v4.0 Scope Definition - Mock Merchant CDE

## Assessment date
2026-12-03

## In-scope components (store/process/transmit CHD or connected to CDE)
| Component | Role | Network | Justification |
|---|---|---|---|
| cde-web | TLS payment front end | cde_cde-net | Transmits CHD over TLS (Req 4) |
| cde-api | Application / logs | cde_cde-net | Processes CHD; writes transaction logs |
| cde-db | Cardholder data store | cde_cde-net | Stores PAN (Req 3) |

## Out-of-scope components (claimed)
| Component | Role | Network | Segmentation claim |
|---|---|---|---|
| oos-marketing | Marketing | cde_oos-net | Isolated from cde-net (to be tested) |

## Segmentation controls to validate
- oos-net must have no network path to cde-db:5432 (Req 11.4.5)
