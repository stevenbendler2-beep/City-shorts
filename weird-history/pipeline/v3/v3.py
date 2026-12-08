import json
P='/home/claude/city-shorts/photos'
S=[]
def add(slug, cover, lines): S.append(dict(slug=slug, cover=cover, lines=lines))
add('roy-sullivan',
    dict(photo=f'{P}/wh-roy-sullivan/05-lightning-strike.jpg', line1='HE WAS STRUCK\nBY LIGHTNING', big='7 TIMES', tagline='...and survived every one.', focus=0.45),
    [("One man was struck by lightning seven times, and lived through every one.", '05-lightning-strike.jpg'),
     ("Roy Sullivan was a park ranger in Shenandoah National Park in Virginia.", '02-shenandoah-national-park.jpg'),
     ("The first strike hit him in 1942 and burned off a toenail.", '06-lightning-strike.jpg'),
     ("Another one set his hair on fire. Another knocked him out of his truck.", '08-skyline-drive-shenandoah.jpg'),
     ("By 1977, he'd been hit seven times, a world record.", '05-lightning-strike.jpg'),
     ("But the strangest part was how people treated him.", '09-skyline-drive-shenandoah.jpg'),
     ("People started keeping their distance from him during storms.", '07-skyline-drive-shenandoah.jpg'),
     ("Two of his ranger hats, scorched by lightning, ended up on display in Guinness World Records exhibits.", '12-park-ranger-hat.jpg')])
for o in json.load(open('/home/claude/wh/work/v3_all.json')):
    add(o['slug'], o['cover'], [tuple(l) for l in o['lines']])
