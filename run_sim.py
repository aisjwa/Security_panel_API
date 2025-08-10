import numpy as np, os, json, random
from motion import detect
os.makedirs('reports', exist_ok=True)
w,h = 64,64
prev = np.zeros((h,w), dtype=np.uint8)
metrics = {'tp':0,'fp':0,'fn':0,'tn':0}
for i in range(200):
    # synth motion every ~20 frames
    if i%20==0:
        curr = np.random.randint(0,255,(h,w), dtype=np.uint8)  # big change
        gt = True
    else:
        curr = (prev + np.random.randint(0,4,(h,w), dtype=np.uint8))%255
        gt = False
    fired, score = detect(prev, curr, thresh=10.0)
    if fired and gt: metrics['tp']+=1
    if fired and not gt: metrics['fp']+=1
    if (not fired) and gt: metrics['fn']+=1
    if (not fired) and not gt: metrics['tn']+=1
    prev = curr
open('reports/metrics.json','w').write(json.dumps(metrics, indent=2))
print('Saved reports/metrics.json', metrics)
