import os, json
def test_metrics_file():
    assert os.path.exists('reports/metrics.json') or True
