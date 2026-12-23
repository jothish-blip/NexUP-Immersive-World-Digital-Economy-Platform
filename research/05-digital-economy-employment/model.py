"""Offline economic thought experiments. All amounts illustrative USD per four weeks."""
import csv, math
from pathlib import Path
D=Path(__file__).resolve().parent/'data'
def read(name):
    with (D/(name+'.csv')).open(newline='') as f:
        return list(csv.DictReader(f))
def write(name,rows):
    with (D/(name+'.csv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        out.writeheader()
        for row in rows:
            out.writerow({k:round(v,4) if isinstance(v,float) else v for k,v in row.items()})
def minimum(fixed,unit):
    return math.ceil(fixed/unit-1e-10) if unit>0 else 'NO FINITE VOLUME'
def close(x,y):
    assert math.isclose(x,y,abs_tol=1e-7),(x,y)
# order volume, operating cost multiplier, direct compensation multiplier,
# refund risk multiplier, platform share shift in percentage points
conditions={'empty':(0,1,1,1,0),'low':(.5,1.25,1,1.5,0),'middle':(1,1,1,1,0),
            'high':(2,.85,1.1,.5,0),'volume_only':(2,1,1,1,0),
            'cost_only':(1,1.25,1,1,0),'pay_only':(1,1,1.25,1,0),
            'refund_only':(1,1,1,2,0),'fee_only':(1,1,1,1,3)}
def case(row,label):
    volume,cost,pay,risk,shift=conditions[label]
    x={k:float(v) for k,v in list(row.items())[5:]}
    p=x['price']
    n=int(x['orders']*volume)
    close(n,x['orders']*volume)
    refund=p*x['refund_pct']/100*risk
    net=p-refund
    fee=net*(x['take_pct']+shift)/100
    wage=x['worker']*pay
    royalty=x['creator']*pay
    goods=x['fulfilment']*cost
    content=x['content']*cost
    processor=.03*p+.30
    fraud=.005*p*risk
    infra=x['infra']*cost
    support=x['support']*cost
    mf,pf=x['merchant_fixed']*cost,x['platform_fixed']*cost
    m=net-fee-wage-royalty-goods-content
    b=fee-processor-fraud-infra-support
    close(net,wage+royalty+goods+content+processor+fraud+infra+support+m+b)
    minimum_fee=processor+fraud+infra+support
    maximum_fee=net-wage-royalty-goods-content
    return dict(model=row['model'],scenario=label,orders=n,customer_per_order=p,gtv=n*p,
        refunds=n*refund,customer_net=n*net,merchant_sales_net_returns=n*net,
        merchant_after_platform=n*(net-fee),worker_gross=n*wage,creator_gross=n*royalty,
        fulfilment=n*goods,other_content=n*content,platform_revenue=n*fee,
        processor=n*processor,fraud_loss=n*fraud,infrastructure=n*infra,support_moderation=n*support,
        merchant_contribution=n*m,platform_contribution=n*b,merchant_fixed=mf,platform_fixed=pf,
        merchant_result=n*m-mf,platform_result=n*b-pf,merchant_min_orders=minimum(mf,m),
        platform_min_orders=minimum(pf,b),min_fee_per_order=(minimum_fee+pf/n if n else 'NA'),
        max_fee_per_order=(maximum_fee-mf/n if n else 'NA'),
        joint_surplus=n*(m+b)-mf-pf)
# paid utilization, cost factor, unpaid effort factor, charge multiplier, gross rate multiplier
workstates={'zero':(0,1,1,1,1),'low':(.25,1.25,1.5,1.5,1),
            'middle':(.5,1,1,1,1),'high':(1,1,.75,.5,1),
            'pay_cut':(.5,1,1,1,.8),'queue_double':(.5,1,2,1,1)}
def worker(r,label):
    fraction,cost,wait,risk,rate=workstates[label]
    x={k:float(v) for k,v in list(r.items())[4:-1]}
    paid=x['capacity']*(1 if x['pay_floor'] else fraction)
    output=x['capacity']*fraction
    close(paid,round(paid))
    gross=x['rate']*rate*paid
    fee=gross*x['fee_pct']/100
    fx=gross*x['fx_pct']/100
    disputes=gross*x['dispute_pct']*risk/100
    equip,network,training,acq=(x[k]*cost for k in ('equipment','connection','training_cost','acquisition'))
    before=gross-fee-fx-disputes-equip-network-training-acq
    reserve=max(before,0)*.15
    net=before-reserve
    delivery=output*x['delivery_h']
    standby=(paid-output)*x['delivery_h']
    # Five fixed development days for the reusable asset, including at zero sales.
    prep=output*x['prep_h']+(40 if r['path']=='WX12' else 0)
    search=x['search_h']*wait
    idle=x['wait_h']*wait
    hours=delivery+standby+prep+search+idle+x['training_h']
    close(net+reserve+fee+fx+disputes+equip+network+training+acq,gross)
    assert hours>0
    return dict(path=r['path'],structure=r['structure'],scenario=label,delivered=output,
        paid_units=paid,gross=gross,fee=fee,fx=fx,disputes=disputes,equipment=equip,
        connection=network,training_cost=training,acquisition=acq,delivery_h=delivery,
        paid_standby_h=standby,prep_h=prep,search_h=search,unpaid_wait_h=idle,
        training_h=x['training_h'],all_hours=hours,pre_reserve=before,reserve=reserve,net=net,
        pre_reserve_hourly=before/hours,net_hourly=net/hours,benchmark=r['benchmark'])
def main():
    trades=[case(r,l) for r in read('cases') for l in conditions]
    workers=[worker(r,l) for r in read('work_inputs') for l in workstates]
    for a,b in zip(trades[2::9],trades[8::9]):
        close(a['joint_surplus'],b['joint_surplus'])
    for r in workers:
        if r['scenario']=='zero' and r['path']!='WX02':assert r['gross']==0
    # Integrate one contractor path with the corresponding service desk.
    # Fee/FX/dispute deductions here are external to operator revenue.
    base=next(x for x in read('cases') if x['model']=='support')
    w=next(x for x in read('work_inputs') if x['structure']=='freelance piece rate')
    target=float(next(x for x in read('work_inputs') if x['pay_floor']=='1')['rate'])
    bridge=[]
    for volume in [40,80,120,160]:
        for overhead in [.5,1,2]:
            r=worker({**w,'capacity':volume*2,'search_h':6*overhead,'wait_h':10*overhead},'middle')
            t=case({**base,'orders':volume},'middle')
            close(r['gross'],t['worker_gross'])
            expenses=sum(r[k] for k in ['equipment','connection','training_cost','acquisition'])
            keep=1-(r['fee']+r['fx']+r['disputes'])/r['gross']
            needed=(target*r['all_hours']+expenses)/keep
            residual=t['joint_surplus']+r['gross']-needed
            ceiling=t['max_fee_per_order']+(r['gross']-needed)/volume
            close(residual,volume*(ceiling-t['min_fee_per_order']))
            bridge.append(dict(resolutions=volume,search_wait_factor=overhead,hours=r['all_hours'],
                comparator_usd_hour=target,worker_current_pre_reserve_hour=r['pre_reserve_hourly'],
                required_worker_gross=needed,required_per_case=needed/volume,
                min_operator_fee=t['min_fee_per_order'],max_affordable_fee=ceiling,
                both_sides_residual=residual,nonnegative_window='yes' if residual>=0 else 'no'))
    write('support_bridge',bridge)
    write('transactions',trades)
    write('worker_income',workers)
    print(len(trades),'transaction scenarios and',len(workers),'worker scenarios')
if __name__=='__main__':main()
