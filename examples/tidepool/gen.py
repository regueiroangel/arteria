import json, math
S=4.4; CX=218; CY=470; SW,SH=436,900
def fx(h): return 150+(h-5.5)*1620/13          # hour -> frame x
def tide(h): return 1.6+1.2*math.cos(2*math.pi*(h-12.5)/12.4)
def fy(m): return 760-(m-0.4)*330/2.4        # metres -> frame y (0.4..2.8 -> 760..430)
def px(X): return round(CX+(X-960)/S,3)
def py(Y): return round(CY+(Y-540)/S,3)
W0,W1=8.5,11.5
hours=[5.5+i*0.5 for i in range(27)]
def dh(h): return -1.2*2*math.pi/12.4*math.sin(2*math.pi*(h-12.5)/12.4)
d=""
for i,h in enumerate(hours):
    if i==0: d=f"M{px(fx(h))} {py(fy(tide(h)))}"; continue
    a=hours[i-1]; k=0.5/3
    d+=f" C{px(fx(a+k))} {py(fy(tide(a)+dh(a)*k))} {px(fx(h-k))} {py(fy(tide(h)-dh(h)*k))} {px(fx(h))} {py(fy(tide(h)))}"
now="M"+" L".join(f"{px(fx(6+i/20))} {py(fy(tide(6+i/20)))}" for i in range(51))
wind={6:5,7:6,8:6,9:7,10:8,11:9,12:12,13:17,14:21,15:24,16:23,17:20,18:16}
FOAM,INK,SUN,MUT="foam","deep","sun","mist"
def wave(per,amp,n=6):
    p=f"M{-per} 0"; x=-per
    for i in range(n*2):
        s=-1 if i%2==0 else 1
        p+=f" C{x+per*0.182:.1f} {s*amp} {x+per*0.318:.1f} {s*amp} {x+per/2:.1f} 0"; x+=per/2
    return p+f" L{x} 1900 L{-per} 1900 Z"
def water(color,ys,per,amp,speed,**k):
    return {"type":"path","d":wave(per,amp),"fill":color,"x":0,"y":0,"check":False,"motionBlur":0,
      "animate":{"x":[[0,-per*0.4],[14,-per*0.4+speed*14,"linear"]],"y":ys},**k}
H={"type":"text","font":"flex","weight":760,"letterSpacing":-0.02,"lineHeight":1.12,"anchor":"top-left","align":"left"}
RISE={"type":"rise","by":"word","stagger":0.05,"duration":0.6,"ease":"out-expo"}
def ex(t): return {"type":"up","duration":0.3,"ease":"in-cubic","distance":50}
T_DOT=10.4; T_FULL=2.6; T_OUT=6.35; T_REST=7.55
SWK=[[T_OUT,2.2],[T_REST,4.6,"in-out-cubic"]]
# ---- screen
curve={"type":"path","d":d,"strokeWidth":2.2,"cap":"round"}
def bars(col,delay=True):
    out=[]
    for i,(h,v) in enumerate(wind.items()):
        hh=v*5.0/S
        out.append({"type":"rect","x":px(fx(h)),"y":py(930),"anchor":"bottom","w":round(64/S,2),"h":hh,"radius":1.6,"fill":col,
          "animate":{"h":[[4.1+i*0.04,0],[4.6+i*0.04,round(hh,2),"out-expo"]]}})
    return out
bx,bw=px(fx(W0)),round((fx(W1)-fx(W0))/S,3); by,bh=py(400),round(550/S,3)
draw=[[2.85,0],[4.55,1,"in-out-cubic"]]
screen=[
 {"type":"rect","x":0,"y":0,"anchor":"top-left","w":SW,"h":SH,"fill":"deep"},
 {**curve,"stroke":"aqua","animate":{"trimEnd":draw,"strokeWidth":SWK}},
 *bars("tealbar"),
 {"type":"rect","x":0,"y":0,"w":6.4,"h":6.4,"radius":3.2,"fill":FOAM,"follow":d,"motionBlur":0,"start":2.85,"end":4.85,"enter":{"type":"pop","duration":0.2},"exit":{"type":"fade","duration":0.25},"animate":{"progress":draw}},
 {"type":"group","x":bx,"y":by,"clip":True,"w":bw,"h":bh,"radius":3,"start":4.9,"animate":{"w":[[4.9,0.05],[5.5,bw,"out-expo"]]},
  "layers":[{"type":"group","x":-bx,"y":-by,"layers":[
    {"type":"rect","x":bx,"y":by,"anchor":"top-left","w":bw,"h":bh,"fill":SUN},
    {**curve,"stroke":"deep","animate":{"strokeWidth":SWK}},
    *[{k:v for k,v in b.items() if k!="animate"} for b in bars("deep")] ]}]},
]
def tx(t,x,y,size,color=FOAM,w=600,anchor="left",**k):
    return {"type":"text","font":"flex","weight":w,"text":t,"x":x,"y":y,"size":size,"color":color,"anchor":anchor,**k}
ui=T_OUT+0.45
up=lambda t:{"type":"up","duration":0.45,"ease":"out-cubic","distance":14}
screen+=[
 {"type":"rect","x":218,"y":26,"w":104,"h":24,"radius":12,"fill":"#021419","start":ui-0.3,"enter":"fade"},
 tx("North Beach",24,88,46,w=760,start=ui,enter=up(0)),
 tx("Today",24,134,34,MUT,start=ui,enter=up(0)),
 {"type":"rect","x":218,"y":262,"w":396,"h":176,"radius":26,"fill":"#0F4551","start":ui,"enter":up(0)},
 tx("Not yet",46,234,66,w=800,letterSpacing=-0.02,start=ui,end=8.85,enter=up(0),exit={"type":"fade","duration":0.12}),
 tx("Good from 8:30",46,302,46,MUT,w=600,start=ui,end=8.85,enter=up(0),exit={"type":"fade","duration":0.12}),
 {"type":"group","start":8.8,"end":T_DOT,"pivot":[218,262],"animate":{"scale":[[8.8,0.86],[9.3,1,"out-back"]]},"enter":{"type":"fade","duration":0.12},"layers":[
   {"type":"rect","x":218,"y":262,"w":396,"h":176,"radius":26,"fill":SUN},
   tx("Go surfing",46,234,66,"deep",w=800,letterSpacing=-0.02,end=T_DOT-0.03,exit={"type":"fade","duration":0.15}),
   tx("Until 11:30",46,302,46,"deep",w=600,end=T_DOT-0.03,exit={"type":"fade","duration":0.15})]},
 {"type":"rect","x":0,"y":0,"w":22,"h":22,"radius":11,"fill":FOAM,"stroke":"deep","strokeWidth":3,"follow":now,"start":7.3,"enter":{"type":"pop","duration":0.35},"animate":{"progress":[[7.5,0],[8.75,1,"in-out-quad"]]}},
 *[tx(t,px(fx(h)),594,26,MUT,anchor="center",start=ui+0.2,enter="fade") for h,t in ((6,"6:00"),(12,"12:00"),(18,"18:00"))],
]
def row(y,name,val,t,**k):
    return [
     {"type":"rect","x":218,"y":y,"w":396,"h":88,"radius":22,"fill":"#0F4551","start":ui+0.1,"enter":up(0)},
     tx(name,46,y,36,w=700,start=ui+0.1,enter=up(0)),
     tx(val,334,y,36,MUT,anchor="right",start=ui+0.1,enter=up(0),motionBlur=0,**k),
     {"type":"rect","x":378,"y":y,"w":44,"h":44,"radius":22,"stroke":"#4E8089","strokeWidth":3,"start":ui+0.1,"enter":up(0)},
     {"type":"rect","x":378,"y":y,"w":48,"h":48,"radius":24,"fill":SUN,"start":t,"enter":{"type":"pop","duration":0.35}},
     {"type":"path","d":f"M{368} {y+1} L{375.5} {y+8.5} L{389} {y-7}","stroke":"deep","strokeWidth":5,"start":t,"animate":{"trimEnd":[[t+0.08,0],[t+0.3,1,"out-cubic"]]}},
    ]
screen+=row(698,"Tide","{value} m",8.65,decimals=1,animate={"value":[[7.5,0.4],[8.75,1.1,"in-out-quad"]]})+row(800,"Wind","{value} km/h",7.75,decimals=0,animate={"value":[[7.5,5],[8.75,7,"in-out-quad"]]})
screen+=[{"type":"rect","x":218,"y":880,"w":130,"h":6,"radius":3,"fill":"#4E8089","start":ui+0.1,"enter":"fade"}]
CARD=(1455,347); IX,IY,DW=507.5,334,68; Z=[0.55,0,0.1,1]
PX,PY=1470,530
phone={"id":"phone","type":"group","start":T_FULL,"end":11.7,"pivot":[218,450],"check":False,
 "animate":{
  "x":[[T_OUT,960-218],[T_REST,PX-218,Z]],
  "y":[[T_OUT,540-450-(CY-450)*S],[T_REST,PY-450,Z],[10.45,PY-450],[11.4,PY+700,"in-cubic"]],
  "scale":[[T_OUT,S],[T_REST,0.98,Z]],
  "rotateY":[[T_OUT,0],[T_REST+0.1,27,Z],[10.8,17,"in-out-cubic"]],
  "rotateX":[[T_OUT,0],[T_REST+0.1,6,Z],[10.8,3,"in-out-cubic"]],
  "rotate":[[T_OUT,0],[T_REST+0.1,-3,Z],[10.8,-2,"in-out-cubic"]]},
 "layers":[
  {"type":"rect","x":218,"y":450,"w":460,"h":924,"radius":64,"fill":"#051D24","stroke":"#5C8790","strokeWidth":2,"shadow":{"blur":60,"x":-36,"y":26,"color":"#08323C55"},"extrude":{"depth":46,"color":"#5F8790"}},
  {"type":"group","z":1,"clip":True,"w":SW,"h":SH,"radius":53,"layers":screen}]}
def lab(t,X,Y,at,size=45,color=MUT,anchor="center",**k):
    return tx(t,X,Y,size,color,anchor=anchor,start=at,end=T_OUT+0.15,enter={"type":"fade","duration":0.35},exit={"type":"fade","duration":0.25},**k)
NX=(231,552)
NAME={**H,"anchor":"left","y":450,"size":330,"weight":860,"color":FOAM,"enter":{"type":"rise","by":"char","stagger":0.03,"duration":0.7,"ease":"out-expo"}}
layers=[
 # 1 question
 {**H,"text":"When is it good\nto surf?","x":150,"y":190,"size":190,"color":"deep","weight":820,"end":2.75,
   "check":False,"animate":{"y":[[0,214],[0.9,190,"out-expo"]]}},
 water("aqua",[[0,790],[0.9,770,"out-cubic"],[1.75,790],[2.6,-200,"in-out-cubic"]],1100,26,-130,end=2.9),
 phone,
 water("deep",[[0,850],[0.9,835,"out-cubic"],[1.9,850],[2.8,-120,"in-out-cubic"]],1400,34,110,end=2.95),
 # 2 chart
 {**H,"text":"Tidepool checks the tide\nand the wind at your beach.","x":150,"y":96,"size":92,"color":FOAM,"start":2.4,"end":T_OUT+0.2,"enter":RISE,"exit":ex(0)},
 lab("Example data",1770,120,2.9,anchor="right"),
 lab("Tide",150,700,3.0,color="aqua",anchor="left",w=700),
 lab("Wind",150,858,4.1,color=MUT,anchor="left",w=700),
 lab("2.8 m",fx(12.5),390,4.0,color="aqua"),
 lab("24 km/h",fx(15),785,4.8),
 *[lab(f"{h}:00",fx(h),990,2.95+i*0.12) for i,h in enumerate((6,9,12,15,18))],
 lab("8:30–11:30",(fx(W0)+fx(W1))/2,815,5.15,size=52,color="deep",w=780),
 # 3 headline
 {**H,"text":"It shows you\nwhen both\nare right.","x":150,"y":350,"size":150,"color":"deep","start":6.95,"end":10.6,"enter":RISE,"exit":ex(0)},
 tx("Example data",150,985,45,"#4A6870",start=7.5,end=10.6,enter={"type":"fade","duration":0.35},exit={"type":"fade","duration":0.25}),
 # 4 end
 water("aqua",[[10.3,1200],[11.35,-200,"in-out-cubic"]],1100,26,-130,start=10.3,end=11.7),
 water("deep",[[10.45,1200],[11.55,-120,"in-out-cubic"]],1400,34,110,start=10.4),
 water("#0F4551",[[11.6,1200],[12.6,960,"out-cubic"],[14,945,"linear"]],1400,30,-150,start=11.5),
 {**NAME,"id":"T","text":"T","x":NX[0],"start":11.2},
 {"id":"stem","type":"group","clip":True,"x":468,"y":370,"w":80,"h":262,"start":11.23,"check":False,"layers":[
   {"type":"rect","x":9,"y":19,"anchor":"top-left","w":61,"h":174,"fill":FOAM,"animate":{"y":[[11.23,300],[11.93,19,"out-expo"]]}}]},
 {**NAME,"id":"depool","text":"depool","x":NX[1],"start":11.26},
 {"id":"dot","type":"rect","x":0,"y":0,"w":70,"h":70,"radius":35,"fill":SUN,"start":T_DOT,"check":False,"animate":{
   "w":[[T_DOT,345],[T_DOT+0.35,DW,"out-cubic"]],"h":[[T_DOT,171],[T_DOT+0.35,DW,"out-cubic"]],"radius":[[T_DOT,26],[T_DOT+0.3,DW/2,"out-cubic"]],
   "rotate":[[T_DOT,-1],[T_DOT+0.3,0]],
   "x":[[T_DOT,CARD[0]],[T_DOT+0.15,CARD[0]],[T_DOT+1.15,IX,"in-out-cubic"]],
   "y":[[T_DOT,CARD[1]],[T_DOT+0.15,CARD[1]],[T_DOT+0.6,190,"out-quad"],[T_DOT+1.15,IY,"in-quad"]]}},
 {**H,"anchor":"center","align":"center","text":"Know when the tide and the wind are right.","x":960,"y":735,"size":66,"weight":560,"letterSpacing":0,"color":MUT,"start":11.9,"enter":{"type":"up","duration":0.5,"distance":30,"ease":"out-cubic"}},
]
json.dump({"size":[1920,1080],"fps":60,"background":"page","motionBlur":0.5,
 "colors":{"page":"#E6EEEB","deep":"#08323C","aqua":"#5CC4C4","tealbar":"#3C7F89","foam":"#F1F7F4","mist":"#A9C6C7","sun":"#FFC531"},
 "scenes":[{"id":"film","duration":14,"layers":layers}]},open("tidepool.json","w"),indent=1,ensure_ascii=False)
