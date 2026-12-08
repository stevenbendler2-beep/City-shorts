# December 2026 weird-history batch: 8 new stories (Dec 12-31 noon gap)
S = []
def add(slug, hook, title, tags, queries, lines):
    S.append(dict(slug=slug, hook=hook, title=title, tags=tags, queries=queries, lines=lines))

add("antikythera", "Divers found a 2,000-year-old\ncomputer in a shipwreck", "Divers found a 2,000-year-old computer in a shipwreck ⚙️🌊",
    ["Antikythera mechanism", "ancient computer", "ancient Greece", "shipwreck"],
    ["Antikythera mechanism", "Antikythera mechanism fragment", "Antikythera island", "Antikythera wreck bronze statue"],
    [("Divers found a two-thousand-year-old computer in a shipwreck.", 0),
     ("In 1900, Greek sponge divers sheltering from a storm near the island of Antikythera found an ancient wreck.", 2),
     ("They brought up bronze statues, pottery, and a lump of corroded bronze and wood that nobody paid attention to.", 3),
     ("Then someone spotted a gear wheel inside it.", 1),
     ("X-rays later revealed about thirty bronze gears, with teeth cut by hand.", 1),
     ("It tracked the sun and the moon, and it could predict eclipses.", 0),
     ("Nothing that complex would be built again for more than a thousand years.", 1),
     ("Scientists call it the world's oldest computer.", 0)])

add("dancing-plague", "A whole town started dancing\nand couldn't stop", "The town that couldn't stop dancing (1518) 💃😵",
    ["Dancing plague of 1518", "Strasbourg", "dancing mania", "mass hysteria"],
    ["Dancing mania Molenbeek", "Petite France Strasbourg", "Strasbourg Cathedral", "Strasbourg historic map"],
    [("In 1518, a woman in Strasbourg started dancing in the street, and she couldn't stop.", 0),
     ("Records call her Frau Troffea, and she danced for days.", 1),
     ("Within a week, dozens of people had joined her.", 1),
     ("By August, as many as four hundred people were caught up in it.", 0),
     ("City leaders decided more dancing was the cure, so they set up a stage and hired musicians.", 2),
     ("It only made things worse. Dancers collapsed from exhaustion.", 0),
     ("Finally, the dancers were taken to a shrine of Saint Vitus, and the strange plague faded away.", 3),
     ("To this day, nobody knows for sure what caused it.", 1)])

add("chicago-raised", "This city lifted its buildings\nwith screws", "Chicago lifted entire buildings out of the mud 🏢⬆️",
    ["Raising of Chicago", "Chicago history", "George Pullman", "engineering"],
    ["Raising of Chicago", "Briggs House Chicago raising", "Lake Street Chicago 1860s", "Chicago 1850s mud street"],
    [("In the eighteen fifties, Chicago lifted whole buildings into the air.", 0),
     ("The city sat on flat, swampy ground, and its streets turned into mud.", 3),
     ("Water had nowhere to drain, and disease spread.", 3),
     ("So the city decided to raise downtown, and lay new sewers underneath.", 0),
     ("Crews slid hundreds of jackscrews under a building and turned them all a little at a time.", 1),
     ("In 1861, about five hundred men lifted the Tremont House hotel six feet, while business carried on inside.", 2),
     ("One of the men running those jobs was a young George Pullman, who later got rich building railroad sleeping cars.", 2),
     ("Chicago really did pick itself up out of the mud.", 0)])

add("ghost-army", "This army fooled the enemy\nwith inflatable tanks", "The army that fought with inflatable tanks 🎈🪖",
    ["Ghost Army", "World War II", "23rd Headquarters Special Troops", "inflatable tanks"],
    ["Ghost Army inflatable tank", "23rd Headquarters Special Troops", "dummy tank World War II", "Rhine crossing 1945"],
    [("In World War Two, the US sent an army of artists to fool the enemy with inflatable tanks.", 0),
     ("It was a secret unit of about eleven hundred men, later nicknamed the Ghost Army.", 1),
     ("Many of them were artists and designers, picked from art schools.", 1),
     ("They set up rubber tanks, trucks, and even airplanes, all filled with air.", 2),
     ("Giant speakers blasted the sounds of troops and tanks, and fake radio messages filled the airwaves.", 1),
     ("Once, two Frenchmen on bicycles were stunned to see four soldiers lift a tank.", 0),
     ("In 1945, their fake army helped draw German forces away from the real Rhine River crossing.", 3),
     ("The whole thing stayed secret for about fifty years.", 2)])

add("voynich", "There's a 600-year-old book\nnobody can read", "The 600-year-old book nobody can read 📜🔐",
    ["Voynich manuscript", "unsolved mystery", "code", "Yale"],
    ["Voynich manuscript", "Voynich manuscript plants", "Voynich manuscript astronomical", "Beinecke Rare Book Library"],
    [("There's a six-hundred-year-old book that nobody on Earth can read.", 0),
     ("It's called the Voynich manuscript, after the book dealer who bought it in 1912.", 0),
     ("It's full of drawings of plants that don't seem to exist.", 1),
     ("There are star charts, strange diagrams, and page after page of an unknown script.", 2),
     ("Codebreakers, linguists, and scientists have all tried to crack it.", 0),
     ("Some thought it was a modern fake, but carbon dating put its pages in the early fourteen hundreds.", 1),
     ("Today, it's kept at a rare book library at Yale University.", 3),
     ("And still, no one can read a single word.", 2)])

add("christmas-ban", "Christmas was once\nillegal in America", "Christmas was once illegal in America 🎄🚫",
    ["Christmas ban", "Puritans", "Massachusetts Bay Colony", "Christmas history"],
    ["Massachusetts Bay Colony", "Puritans New England", "Boston 17th century", "Christmas tree candles"],
    [("Christmas was once against the law in Massachusetts.", 0),
     ("In 1659, the Puritan leaders of the Massachusetts Bay Colony banned celebrating it.", 0),
     ("They saw it as an excuse for wild partying, with no basis in the Bible.", 1),
     ("Anyone caught feasting or skipping work on Christmas could be fined five shillings.", 2),
     ("The ban lasted twenty-two years.", 2),
     ("In 1681, under pressure from England, the colony finally dropped it.", 0),
     ("Even then, many New Englanders kept treating Christmas like a normal workday for years.", 1),
     ("So enjoy your Christmas. It wasn't always allowed.", 3)])

add("wojtek", "A bear served as a soldier\nin World War Two", "The bear who served in the army 🐻🎖️",
    ["Wojtek", "soldier bear", "World War II", "Polish army"],
    ["Wojtek bear", "Wojtek bear statue", "Syrian brown bear", "Monte Cassino abbey"],
    [("During World War Two, a bear served in the Polish army.", 0),
     ("In 1942, Polish soldiers adopted an orphaned bear cub and named him Wojtek.", 2),
     ("Pets weren't allowed, so they officially enlisted him as a private, with his own serial number.", 0),
     ("He wrestled with the troops, drank beer, and was known to eat cigarettes.", 0),
     ("At the Battle of Monte Cassino in 1944, soldiers said he carried heavy crates of artillery shells.", 3),
     ("He was promoted to corporal, and his unit put a bear carrying a shell on its badge.", 0),
     ("After the war, he retired to the Edinburgh Zoo, where old comrades came to visit.", 2),
     ("Today, statues of Wojtek stand in Scotland and Poland.", 1)])

add("lost-days", "Britain deleted 11 days\nfrom the calendar", "Britain deleted 11 days from the calendar 📅❓",
    ["1752", "Gregorian calendar", "calendar change", "New Year"],
    ["An Election Entertainment Hogarth", "Gregorian calendar", "Calendar New Style Act 1750", "antique clock face"],
    [("In 1752, Britain deleted eleven days from the calendar.", 2),
     ("People went to bed on Wednesday, September second, and woke up on Thursday, September fourteenth.", 3),
     ("Britain was still using the old Julian calendar, which had slowly drifted out of step with the sun.", 1),
     ("Most of Europe had already switched to the Gregorian calendar.", 1),
     ("Some people grumbled that eleven days had been stolen from their lives.", 0),
     ("The American colonies skipped those days too.", 3),
     ("The same law moved New Year's Day from March twenty-fifth to January first.", 2),
     ("So tonight at midnight, you can thank a law from 1752.", 3)])
