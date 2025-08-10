# Camera Motion Detection QA (Public-safe)

Evaluate motion detection sensitivity/cooldown using **synthetic frames** (no real video). 
Shows how to compute simple metrics and false positive rate.

## Quick start
```bash
pip install -r requirements.txt
python scripts/run_sim.py
pytest -q
```
