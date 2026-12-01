import json
from decimal import Decimal
from marketplace.engine import Agent, Opportunity, match, commission_preview
if __name__=="__main__":
    agents=[Agent("DEMO-01","demo",("chemical",),("Gujarat",),8,True),Agent("DEMO-02","demo",("chemical",),("Gujarat",),4,True),Agent("DEMO-03","demo",("plastic",),("Maharashtra",),10,True)]
    print(json.dumps({"synthetic":True,"matches":match("demo",Opportunity("OP-01","demo","chemical","Gujarat"),agents),"commission":commission_preview(Decimal("250000"),Decimal("2.5"))},indent=2))
