# Architecture

```
Data Providers → Data Health → Research Layers → Evidence Store
                                              ↓
                                         Critic
                                              ↓
                                    Scenario File Builder
                                              ↓
                                    Outcome Tracker (freeze + later match)
```

- Calculations live in the layers (code).
- AI components (when added) explain and reconcile; they do not invent numbers.
- Every important sentence in a report must reference an EvidenceRecord.
- Research files are frozen at creation and later scored at 15m / 1h / 4h / 24h.

Shadow / research mode only.
