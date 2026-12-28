"""GTM experiment test planner. Standard library only."""
import math

def required_sample_size(baseline,mde,power_z=0.84,alpha_z=1.96):
    """Approximate sample size per variant for a two proportion test."""
    if not 0<baseline<1 or mde<=0: raise ValueError("baseline must be a rate and mde positive")
    p1=baseline; p2=min(0.999,baseline+mde); pooled=(p1+p2)/2
    numerator=(alpha_z*math.sqrt(2*pooled*(1-pooled))+power_z*math.sqrt(p1*(1-p1)+p2*(1-p2)))**2
    return math.ceil(numerator/(mde**2))

def readiness_score(test):
    checks={"hypothesis":bool(test.get("hypothesis")),"primary_metric":bool(test.get("primary_metric")),
            "guardrails":bool(test.get("guardrails")),"owner":bool(test.get("owner")),
            "decision_date":bool(test.get("decision_date")),"tracking_checked":bool(test.get("tracking_checked"))}
    return {"score":round(sum(checks.values())/len(checks)*100),"missing":[k for k,v in checks.items() if not v]}

def evaluate_result(control_n,control_conv,variant_n,variant_conv,guardrails_ok=True):
    pc=control_conv/control_n; pv=variant_conv/variant_n
    pooled=(control_conv+variant_conv)/(control_n+variant_n)
    se=math.sqrt(pooled*(1-pooled)*(1/control_n+1/variant_n)) if pooled else 0
    z=(pv-pc)/se if se else 0
    lift=round((pv-pc)/pc*100,1) if pc else 0.0
    if not guardrails_ok: decision="stop, guardrail breached"
    elif z>=1.96 and pv>pc: decision="scale"
    elif z<=-1.96: decision="stop, variant worse"
    else: decision="iterate, not conclusive"
    return {"control_rate":round(pc,4),"variant_rate":round(pv,4),"lift_pct":lift,
            "z_score":round(z,2),"decision":decision}

def demo_test():
    return {"name":"Open source quickstart landing page","hypothesis":"A five minute setup promise lifts workspace creation",
            "primary_metric":"workspace creation rate","guardrails":["support tickets","activation quality"],
            "owner":"Growth","decision_date":"2027-02-15","tracking_checked":True}

def main():
    test=demo_test(); print("Test:",test["name"])
    print("Readiness:",readiness_score(test))
    print("Sample size per variant for 20 percent baseline and 3 point effect:",
          required_sample_size(0.20,0.03))
    print("Result:",evaluate_result(3000,600,3000,690,guardrails_ok=True))
    print("Guardrail breach result:",evaluate_result(3000,600,3000,690,guardrails_ok=False))

if __name__=="__main__": main()
