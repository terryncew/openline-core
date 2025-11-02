#!/usr/bin/env python3
import json, uuid, hashlib
from datetime import datetime, timezone

def toy_logits(seed=7, n=32):
    x=[]; v=seed*1103515245+12345
    for _ in range(n):
        v=(v*1103515245+12345)&0x7fffffff
        x.append((v%100000)/100000.0)
    return x

def emulate_bf16(vals):
    out=[]
    for v in vals:
        q=round(v*128)/128.0
        out.append(min(1.0,max(0.0,q)))
    return out

def stress_metric(vals):
    m=sum(vals)/len(vals)
    var=sum((v-m)**2 for v in vals)/len(vals)
    return max(0.0,min(1.0,var*3))

def drift_metric(a,b):
    s=sum(abs(x-y) for x,y in zip(a,b))/len(a)
    return max(0.0,min(1.0,s*2))

def coherence_metric(vals):
    cm=sum(1.0-abs(v-0.5)*2 for v in vals)/len(vals)
    return max(0.0,min(1.0,cm))

def digest(model_fp, cfg_fp, td, idt):
    h=hashlib.blake2s()
    h.update(f"{model_fp}|{cfg_fp}|{td}/{idt}".encode())
    return h.hexdigest()

def make_receipt(train_dtype,infer_dtype,base,pert,model_family="demo-llm", listed_sensitive=True):
    dials={
        "stress":stress_metric(pert),
        "drift":drift_metric(base,pert),
        "coherence":coherence_metric(pert),
        "precision_consistency":1.0 if train_dtype==infer_dtype else 0.0,
        "precision_risk":(0.5 if train_dtype!=infer_dtype else 0.0)+(0.5 if (train_dtype!=infer_dtype and listed_sensitive) else 0.0)
    }
    badge="RED" if (dials["stress"]>0.85 or dials["drift"]>0.85) else ("AMBER" if train_dtype!=infer_dtype else "GREEN")
    now=datetime.now(timezone.utc).isoformat()
    rid=str(uuid.uuid4()); model_fp="demo-fingerprint"; cfg_fp="demo-config"
    return {
      "version":"OLR/1.5-P","issued_at":now,
      "model":{"family":model_family,"fingerprint":model_fp},
      "precision":{"train_dtype":train_dtype,"infer_dtype":infer_dtype,"mismatch":train_dtype!=infer_dtype,"note":"Declared only; no activations logged."},
      "run":{"id":rid,"ts":now},
      "dials":dials,"badge":badge,
      "signature":{"alg":"none","pub":"","sig":"","digest":digest(model_fp,cfg_fp,train_dtype,infer_dtype)}
    }

def main():
    base=toy_logits(); fp16=base[:]; bf16e=emulate_bf16(base)
    r1=make_receipt("fp16","fp16",base,fp16)
    r2=make_receipt("fp16","bf16",base,bf16e)
    with open("receipt.fp16.json","w") as f: json.dump(r1,f,indent=2)
    with open("receipt.bf16e.json","w") as f: json.dump(r2,f,indent=2)
    print("Wrote receipt.fp16.json & receipt.bf16e.json")
    for k in ["stress","drift","coherence","precision_consistency","precision_risk"]:
        print(f"{k:22s} fp16={r1['dials'][k]:.3f}  bf16e={r2['dials'][k]:.3f}")

if __name__=="__main__": main()
