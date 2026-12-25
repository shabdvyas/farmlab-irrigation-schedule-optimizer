def simulate(days=60,capacity=120,start=100):
    soil,events,stress,total=start,[],0,0.0
    rain={5:18,13:10,22:25,31:8,40:20,52:14}
    for day in range(1,days+1):
        kc=0.6 if day<20 else 1.05 if day<45 else 0.8
        etc=5.2*kc; soil=min(capacity,soil+rain.get(day,0))-etc
        if soil<capacity*0.45:  # irrigate back to 90% capacity
            amount=capacity*0.9-soil; total+=amount; events.append((day,amount)); soil=capacity*0.9
        if soil<capacity*0.3: stress+=1
    return events,total,stress,soil
if __name__=="__main__":
    events,total,stress,soil=simulate()
    for day,mm in events: print(f"Day {day:2d}: irrigate {mm:.0f} mm")
    print(f"{len(events)} irrigations, total {total:.0f} mm ({total*10:.0f} m3/ha), stress days {stress}, final soil {soil:.0f} mm")
    for cap in (80,120,160):
        e,t,s,_=simulate(capacity=cap,start=cap*0.85)
        print(f"Soil capacity {cap} mm -> {len(e)} irrigations, {t:.0f} mm total")
