import json, month
P='/home/claude/city-shorts/photos'
picks=json.load(open('picks.json'))
SRC={s['slug']:s for s in month.S}
EXCL={'moon-hoax':['04-john-herschel.jpg'],'eiffel-con':['05-victor-lustig.jpg'],'emperor-norton':['01-emperor-norton.jpg','02-emperor-norton.jpg'],
      '1904-marathon':['05-thomas-hicks-marathon-1904.jpg','06-thomas-hicks-marathon-1904.jpg','09-felix-carvajal.jpg'],
      'miss-unsinkable':['01-violet-jessop.jpg']}
REPL={'moon-hoax':{'1':['10-new-york-sun-1835.jpg','09-full-moon.jpg']},
      'eiffel-con':{'1':['01-eiffel-tower-1920s.jpg','12-eiffel-tower.jpg']},
      'emperor-norton':{'0':['03-san-francisco-1870s.jpg','05-san-francisco-1870s.jpg']},
      '1904-marathon':{'1':['04-thomas-hicks-marathon-1904.jpg','11-1904-world-s-fair-st-louis.jpg'],'2':['02-1904-summer-olympics-marathon.jpg']},
      'miss-unsinkable':{'0':['04-rms-olympic.jpg','09-rms-titanic.jpg']}}
# slug: (cover photo, line1, big, tagline, focus), new first line or None, {line_idx: new text}, (insert_before_idx, mid text, mid photo)
D={
'moon-hoax':('03-great-moon-hoax-lithograph.jpg','A NEWSPAPER FOUND\nLIFE ON THE','MOON','...and New York believed it.',0.5,
  "In 1835, a newspaper told New York it had found bat-people living on the moon.",{},(4,"But here's the strangest part.",'09-full-moon.jpg')),
'flannan-isles':('x01-scottish-lighthouse-storm.jpg','THREE KEEPERS\nVANISHED FROM A','LIGHTHOUSE','...and were never found.',0.5,
  "In 1900, three lighthouse keepers vanished from a tiny Scottish island without a trace.",{},(4,"And then it got even stranger.",'x04-outer-hebrides-sea-cliffs.jpg')),
'halley-1910':('01-halley-s-comet-1910.jpg','PEOPLE BOUGHT PILLS\nTO SURVIVE A','COMET','...in 1910.',0.5,
  "In 1910, people bought pills to survive a comet.",{},(4,"But the strangest part was what they bought.",'02-halley-s-comet-1910.jpg')),
'1904-marathon':('04-thomas-hicks-marathon-1904.jpg','THE STRANGEST\nOLYMPIC','MARATHON','...ever run.',0.5,
  "The 1904 Olympic marathon may be the strangest race in history.",{},(4,"But the real winner's story is even stranger.",'01-1904-summer-olympics-marathon.jpg')),
'eiffel-con':('02-eiffel-tower-1920s.jpg','A CON MAN SOLD\nTHE','EIFFEL TOWER','...and got away with it.',0.5,
  "In 1925, a con man sold the Eiffel Tower, and got away with it.",{},(5,"But that's not even the craziest part.",'11-eiffel-tower.jpg')),
'emperor-norton':('03-san-francisco-1870s.jpg','A BROKE MAN\nBECAME EMPEROR OF','THE USA','...and a whole city played along.',0.5,
  "A broke man declared himself Emperor of the United States, and a whole city played along.",
  {1:"In 1859, Joshua Norton had lost his fortune, so he sent a letter to a newspaper naming himself Emperor.",6:"The Bay Bridge was built, just like the emperor ordered."},
  (6,"But the strangest part came decades later.",'07-san-francisco-oakland-bay-bridge.jpg')),
'tulip-mania':('01-semper-augustus-tulip.jpg','ONE FLOWER COST\nAS MUCH AS A','HOUSE','...then the market crashed.',0.5,
  "In the 1630s, one tulip bulb could cost as much as a house.",{},(3,"But it got even crazier.",'05-tulip-mania.jpg')),
'christmas-truce':('01-christmas-truce-1914.jpg','ENEMY SOLDIERS\nSTOPPED A WAR FOR','CHRISTMAS','...one night in 1914.',0.5,
  "In 1914, enemy soldiers stopped a world war to celebrate Christmas together.",{},(4,"And what happened next is hard to believe.",'03-christmas-truce-1914.jpg')),
'roy-sullivan':None,
'headless-chicken':('x03-rooster-portrait.jpg','THIS CHICKEN LIVED\n18 MONTHS WITH','NO HEAD','...and became famous.',0.5,
  "A chicken lived for eighteen months with no head. This really happened.",{1:"In 1945, farmer Lloyd Olsen in Colorado chopped off a rooster's head for dinner, but the axe missed part of the brain stem."},(3,"But it gets even stranger.",'x02-rooster-portrait.jpg')),
'beer-flood':('01-horse-shoe-brewery-london.jpg','LONDON WAS HIT\nBY A FLOOD OF','BEER','...in 1814.',0.5,
  "In 1814, a tidal wave of beer crashed through the streets of London.",{},(5,"But what happened in court was even stranger.",'08-brewery-vat.jpg')),
'cher-ami':('08-carrier-pigeon-world-war-i.jpg','A PIGEON SAVED\nNEARLY','200 SOLDIERS','...and won a medal.',0.5,
  "A pigeon saved nearly two hundred soldiers in World War One.",{},(4,"And what that bird did next is unbelievable.",'09-carrier-pigeon-world-war-i.jpg')),
'miss-unsinkable':('07-rms-titanic.jpg','SHE SURVIVED\nTHE TITANIC...','AND ITS SISTER','...the woman they called unsinkable.',0.5,
  "One woman survived the Titanic, and then its sister ship sank under her too.",{},(5,"But her bad luck wasn't over.",'10-hmhs-britannic.jpg')),
'galloping-gertie':('01-tacoma-narrows-bridge-collapse.jpg','THIS BRIDGE\nTWISTED ITSELF','APART','...in the wind.',0.5,
  "In 1940, a giant bridge twisted itself apart in the wind.",{},(3,"But one windy day, things got much worse.",'06-tacoma-narrows-bridge-1940.jpg')),
'no-summer':('11-new-england-snow-farm.jpg','THE YEAR\nSUMMER NEVER','CAME','...and it snowed in June.',0.5,
  None,{5:"A group of writers there were stuck inside by endless storms, so they held a contest to write ghost stories."},(5,"But the strangest result came from a stormy lake in Switzerland.",'05-year-without-a-summer.jpg')),
'carrington-event':('09-solar-flare.jpg','THE SUN MADE\nTELEGRAPHS','SPARK','...in 1859.',0.5,
  "In 1859, the sun hit Earth so hard that telegraph lines threw sparks.",{},(3,"And then things got really strange.",'03-aurora-borealis.jpg')),
'antikythera':('01-antikythera-mechanism.jpg','DIVERS FOUND A\n2,000-YEAR-OLD','COMPUTER','...in a shipwreck.',0.5,
  None,{},(4,"And what scientists found inside was even stranger.",'05-antikythera-mechanism-fragment.jpg')),
'dancing-plague':('01-dancing-mania-molenbeek.jpg','A WHOLE CITY\nCOULDN\'T STOP','DANCING','...Strasbourg, 1518.',0.5,
  "In 1518, a whole city started dancing, and people couldn't stop.",{1:"It started with one woman in Strasbourg. Records call her Frau Troffea, and she danced for days.",5:"Dancers collapsed from exhaustion."},(4,"And the city's solution made it even worse.",'08-strasbourg-cathedral.jpg')),
'chicago-raised':('05-briggs-house-chicago-raising.jpg','CHICAGO LIFTED\nITS BUILDINGS','WITH SCREWS','...right out of the mud.',0.5,
  "Chicago once jacked entire buildings into the air, while business went on inside.",{5:"In 1861, about five hundred men lifted the Tremont House hotel six feet."},(4,"But the way they did it is the craziest part.",'x14-jackscrew.jpg')),
'ghost-army':('x10-dummy-sherman-tank.jpg','THE ARMY THAT\nFOUGHT WITH','FAKE TANKS','...and fooled the enemy.',0.5,
  None,{},(4,"But the strangest trick was what you could hear.",'x01-inflatable-tank.jpg')),
'voynich':('01-voynich-manuscript.jpg','THE 600-YEAR-OLD\nBOOK NOBODY','CAN READ','...not even one word.',0.5,
  None,{},(4,"And here's what makes it so strange.",'07-voynich-manuscript-astronomical.jpg')),
'christmas-ban':('12-christmas-tree-candles.jpg','CHRISTMAS WAS\nONCE','ILLEGAL','...in America.',0.5,
  "Christmas was once against the law in America.",{},(3,"So they did something shocking.",'x10-boston-1690.jpg')),
'wojtek':('03-wojtek-bear.jpg','THIS BEAR SERVED\nIN THE','ARMY','...in World War Two.',0.5,
  None,{},(4,"But what he did in battle is the most amazing part.",'02-wojtek-bear.jpg')),
'lost-days':('13-antique-clock-face.jpg','BRITAIN DELETED','11 DAYS','...from the calendar.',0.5,
  None,{4:"And the strange part? Some people thought they'd lost eleven days of their lives."},None),
}
import dec
DS={s['slug']:s for s in dec.S}
out=[]
for slug,d in D.items():
    if d is None: continue
    photo,l1,big,tag,foc,first,edits,mid=d
    src=SRC.get(slug) or DS[slug]
    pk={k:[f for f in v if f not in EXCL.get(slug,[])] for k,v in picks[slug].items()}
    pk.update(REPL.get(slug,{}))
    used={}; lines=[]
    for i,(txt,q) in enumerate(src['lines']):
        q=str(q); lst=pk.get(q) or [f for v in pk.values() for f in v]
        n=used.get(q,0); used[q]=n+1; f=lst[n%len(lst)]
        lines.append([edits.get(i,txt),f])
    if first: lines[0][0]=first
    if mid: lines.insert(mid[0],[mid[1],mid[2]])
    pool=[f for v in pk.values() for f in v]; cnt={}
    for l in lines: cnt[l[1]]=cnt.get(l[1],0)+1
    for i in range(1,len(lines)):
        if lines[i][1]==lines[i-1][1]:
            nxt=lines[i+1][1] if i+1<len(lines) else None
            alts=sorted({f for f in pool if f not in (lines[i-1][1],nxt)}, key=lambda f:cnt.get(f,0))
            if alts: cnt[lines[i][1]]-=1; lines[i][1]=alts[0]; cnt[alts[0]]=cnt.get(alts[0],0)+1
    out.append(dict(slug=slug,cover=dict(photo=f'{P}/wh-{slug}/{photo}',line1=l1,big=big,tagline=tag,focus=foc),lines=lines,title=src['title'],tags=src['tags']))
json.dump(out,open('v3_all.json','w'),indent=1,ensure_ascii=False)
for o in out:
    print('##',o['slug']); [print('  ',l[1][:28].ljust(28),l[0]) for l in o['lines']]
