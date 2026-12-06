#!/usr/bin/env python3
"""KDP: Large Print Word Search for Adults – 100 rejtvény, 13×13 rács, 12 szó, nagy betű; irány: jobbra, lefelé, átlósan lefelé
(soha visszafelé). Fekete-fehér, 8.5x11, fehér háttér, megoldások 6/oldal. OSSZEFUZES.md #1 (T1 trend).
  python3 scripts/build_kdp_word_search.py  → kdp/large-print-word-search/interior.pdf + meta.json
  utána: python3 scripts/make_ws_cover_art.py + kdp_cover.py (lásd KDP_FELTOLTES.md)"""
import json, random
from pathlib import Path
import kdp_books as K

SLUG = "large-print-word-search"; N = 13
TITLE = "Large Print Word Search for Adults"
DIRS = [(0, 1), (1, 0), (1, 1)]
THEMES = """In the Garden: ROSE TULIP DAISY SPADE HOSE SEEDS SOIL BENCH FENCE PATH PANSY LILY
At the Seaside: WAVES SAND SHELL BOAT GULL PIER SUN TOWEL CRAB TIDE DUNE BREEZE
Kitchen Things: KETTLE SPOON PLATE BOWL OVEN APRON WHISK TOASTER LADLE FORK TRAY CUP
Birds: ROBIN SPARROW OWL EAGLE WREN DOVE FINCH HERON CROW SWAN DUCK HAWK
Fruit Basket: APPLE PEAR PLUM GRAPE MELON LEMON PEACH CHERRY KIWI MANGO LIME FIG
Winter Days: SNOW FROST SCARF MITTENS FIRE COCOA SLED ICE BOOTS QUILT STORM COAT
Old Time Music: WALTZ PIANO BANJO SWING JAZZ VIOLIN CHOIR TUNE HARP SONG RADIO DRUM
Baking Day: FLOUR SUGAR BUTTER EGGS DOUGH YEAST CAKE PIE OVEN BREAD SCONE TART
Trees: OAK MAPLE BIRCH PINE WILLOW ELM CEDAR ASH BEECH FIR HOLLY POPLAR
On the Farm: BARN COW HORSE SHEEP GOAT HEN TRACTOR HAY FIELD PIG GATE MILK
Colors: RED BLUE GREEN YELLOW PURPLE ORANGE PINK BROWN BLACK WHITE GRAY GOLD
Flowers: IRIS POPPY ASTER VIOLET LILAC DAHLIA ORCHID PEONY LOTUS CROCUS SAGE MUM
Around the House: SOFA LAMP CLOCK RUG DOOR WINDOW SHELF STAIRS CHAIR TABLE MIRROR BED
Things in Space: MOON STAR SUN COMET PLANET ORBIT MARS VENUS GALAXY ROCKET EARTH SKY
Weather: RAIN CLOUD WIND SUNNY FOG HAIL MIST THUNDER STORM BREEZE SLEET HEAT
Breakfast: TOAST EGGS BACON JAM OATS HONEY COFFEE TEA JUICE MUFFIN CEREAL MILK
Sewing Box: NEEDLE THREAD BUTTON PIN THIMBLE SCISSORS YARN HEM SEAM LACE ZIPPER PATCH
Pets: DOG CAT FISH RABBIT PARROT HAMSTER TURTLE PONY MOUSE LEASH BOWL COLLAR
Travel: TRAIN PLANE MAP TICKET HOTEL SUITCASE BUS CRUISE BEACH CAMERA PASSPORT TOUR
Vegetables: CARROT PEAS ONION LEEK BEAN CORN KALE POTATO CELERY BEET RADISH TOMATO
Games Night: CARDS CHESS DICE BINGO PUZZLE DOMINO TEAM SCORE WINNER BOARD TOKEN TURN
Spring: BLOOM NEST LAMB TULIP BUD RAIN GREEN CHICK MEADOW BREEZE SPROUT DAWN
Summer: PICNIC SWIM BEACH SUN LEMONADE CAMP HIKE FAN SHADE BERRY GRILL ICE
Autumn: LEAVES ACORN HARVEST PUMPKIN APPLE CIDER RAKE SCARF FOG CHESTNUT HAY MAPLE
Happy Memories: WEDDING PICNIC DANCE LETTER FRIEND SMILE PHOTO HOLIDAY FAMILY GARDEN SONG HOME
Ocean Life: WHALE DOLPHIN SHARK CORAL OCTOPUS SEAL TURTLE KELP SQUID OYSTER EEL REEF
Musical Instruments: GUITAR FLUTE CELLO TRUMPET ORGAN TUBA OBOE CLARINET BUGLE HARP CYMBAL BASS
In the Bakery: BAGEL CROISSANT DONUT ROLL PRETZEL CUPCAKE COOKIE BUN ECLAIR STRUDEL LOAF CRUST
Cheese Board: CHEDDAR BRIE GOUDA FETA SWISS EDAM CAMEMBERT CRACKER GRAPES OLIVES HONEY FIGS
Dog Breeds: BEAGLE POODLE BOXER PUG COLLIE TERRIER HUSKY CORGI SPANIEL DALMATIAN LAB SETTER
Cat Life: WHISKERS PAWS PURR NAP KITTEN TABBY YARN CLAWS MEOW CATNIP SUNBEAM TAIL
Herbs and Spices: BASIL THYME MINT PARSLEY DILL OREGANO CUMIN GINGER PEPPER NUTMEG CLOVE CHIVES
At the Library: BOOK SHELF CARD QUIET NOVEL AUTHOR PAGE STORY ATLAS POETRY LOAN READER
Tea Time: TEAPOT SAUCER CUP SCONE CREAM LEMON SUGAR BISCUIT KETTLE HONEY LEAVES CHINA
Things That Fly: KITE BALLOON PLANE BIRD BEE BUTTERFLY JET DRONE MOTH GLIDER HAWK BAT
Camping Trip: TENT FIRE LANTERN CANOE TRAIL MAP COMPASS SLEEPING STARS HIKE CABIN LOG
Ice Cream Parlor: VANILLA SCOOP CONE SUNDAE CHERRY SPRINKLES FUDGE MINT SHAKE WAFFLE SPOON NUTS
Knitting Corner: YARN NEEDLES WOOL PURL STITCH SCARF SOCKS SHAWL HAT ROW LOOP CABLE
Board Games: CHESS CHECKERS SCRABBLE DICE PAWN KING QUEEN ROOK KNIGHT BISHOP BOARD MOVE
Rivers and Lakes: STREAM POND CREEK BANK DAM FERRY ROWBOAT TROUT REEDS SHORE MARSH DELTA
Mountains: PEAK SUMMIT VALLEY RIDGE CLIFF SNOW GLACIER TRAIL SLOPE CAVE ROCK ALPINE
In the Forest: MOSS FERN DEER OWL PINE TRAIL LOG STREAM ACORN FOX BADGER MUSHROOM
Garden Birds: ROOK ROBIN WREN BLACKBIRD STARLING FINCH THRUSH JAY MAGPIE DOVE SPARROW NUTHATCH
Sunday Dinner: ROAST GRAVY POTATOES PEAS CARROTS STUFFING PUDDING CUSTARD TABLE FAMILY NAPKIN TOAST
Picnic Basket: BLANKET SANDWICH LEMONADE APPLE BASKET CHEESE GRAPES NAPKIN SHADE GRASS ANTS FLASK
Hobbies: PAINTING KNITTING FISHING GARDENING READING BAKING HIKING SINGING DANCING CHESS SEWING DRAWING
Things With Wheels: BICYCLE BUGGY BUS WAGON TRAIN TRUCK CART SCOOTER TRAM TRACTOR CARAVAN SKATES
Jewelry Box: TIARA NECKLACE PEARL BROOCH LOCKET BRACELET EARRING CHARM GOLD SILVER CHAIN GEM
In the Toolshed: HAMMER SAW DRILL NAILS SCREW WRENCH LADDER RAKE SHOVEL BUCKET HOE PLIERS
At the Doctor: NURSE CHART PULSE HEART LUNGS SCALE CHECKUP PILLS DOCTOR CLINIC HEALTH REST
Wild Animals: LION TIGER ZEBRA GIRAFFE BEAR WOLF FOX MOOSE BISON LEOPARD PANDA KOALA
Ballroom: WALTZ TANGO FOXTROT RUMBA SAMBA GOWN PARTNER STEP SPIN BOW MUSIC FLOOR
Cozy Evening: BLANKET FIRE SLIPPERS COCOA CANDLE BOOK SOFA QUILT LAMP SOUP SWEATER CAT
Pasta Night: SPAGHETTI LASAGNA RAVIOLI PENNE SAUCE GARLIC BASIL CHEESE MEATBALL OLIVE TOMATO FORK
Old Fashioned Sweets: TOFFEE FUDGE LICORICE GUMDROP CARAMEL LOLLIPOP TAFFY MINT TRUFFLE CANDY NOUGAT PRALINE
Sports: TENNIS GOLF SOCCER RUGBY HOCKEY CRICKET BOWLING ROWING SKIING CYCLING BOXING DARTS
At the Post Office: STAMP LETTER PARCEL POSTCARD ENVELOPE MAILBOX ADDRESS COUNTER QUEUE SCALE LABEL TAPE
Ways to Relax: NAP BATH WALK MUSIC TEA PUZZLE GARDEN READ STRETCH BREATHE KNIT SMILE
Rainy Day: UMBRELLA PUDDLE BOOTS RAINCOAT DRIP CLOUDS THUNDER WINDOW BOARDGAME COCOA SPLASH GREY
Seasons and Months: SPRING SUMMER AUTUMN WINTER MARCH APRIL JUNE JULY AUGUST MAY OCTOBER JANUARY
Insects: MANTIS ANT BEETLE MOTH CRICKET LADYBUG WASP TERMITE GNAT FIREFLY HORNET APHID
At the Market: STALL APPLES PRICE BASKET FLOWERS CHEESE BREAD EGGS HONEY FARMER CASH BAG
Desserts: PIE CAKE TART MOUSSE TRIFLE CRUMBLE CUSTARD JELLY PUDDING SORBET MERINGUE BROWNIE
Things That Are Round: BALL WHEEL COIN PLATE CLOCK ORANGE MOON BUTTON RING DONUT PIZZA GLOBE
Family Tree: MOTHER FATHER SISTER BROTHER AUNT UNCLE COUSIN NIECE NEPHEW GRANDMA GRANDPA BABY
On the Road: MAP ROUTE SIGN HIGHWAY BRIDGE TUNNEL EXIT LANE DETOUR MOTEL DINER FUEL
Sea Shore Walk: PEBBLE DRIFTWOOD SHELL SEAWEED GULL CLIFF TIDE FOAM LIGHTHOUSE CRAB SAND BREEZE
Gemstones: RUBY EMERALD SAPPHIRE DIAMOND OPAL PEARL AMBER JADE TOPAZ GARNET QUARTZ ONYX
Things in a Classroom: DESK CHALK BOARD PENCIL RULER ERASER BOOK GLOBE TEACHER LESSON BELL MAP
Soup Pot: TOMATO LENTIL ONION CHICKEN NOODLE BROTH LEEK POTATO PEA BARLEY CARROT STOCK
Kinds of Hats: BERET BONNET CAP FEDORA HELMET TOPHAT BOWLER BEANIE TURBAN STRAW VISOR CROWN
Weekend Plans: BRUNCH MARKET WALK MOVIE VISIT GARDEN PARK NAP CHURCH LUNCH CALL PICNIC
Shapes: CIRCLE SQUARE TRIANGLE OVAL HEART STAR DIAMOND CUBE SPHERE CONE ARROW CROSS
At the Zoo: KEEPER MONKEY PENGUIN SEAL CAMEL LLAMA HIPPO RHINO PARROT OTTER GORILLA ELEPHANT
Bread Basket: RYE SOURDOUGH BAGUETTE BRIOCHE BAP PITA NAAN ROLL TOAST CRUST LOAF WHEAT
Things in a Purse: WALLET KEYS LIPSTICK COMB TISSUE PEN MIRROR PHONE COINS GLASSES MINTS NOTEBOOK
Christmas Morning: STOCKING TREE GIFT RIBBON BOW STAR CANDY CAROL SNOW BELLS TURKEY CANDLE
Valentine Day: HEART ROSES CARD LOVE CHOCOLATE KISS CUPID LACE RED POEM HUG DATE
Easter Time: BUNNY EGGS BASKET CHICK LILY HUNT SPRING BONNET LAMB CHOCOLATE DAFFODIL PARADE
Thanksgiving: TURKEY PIE GRAVY FAMILY HARVEST THANKS CORN YAMS STUFFING FEAST GRACE PUMPKIN
Birthday Party: CAKE CANDLES BALLOON GIFT PARTY CARD WISH GAMES FRIENDS HAT SONG CLOWN
At the Movies: TICKET POPCORN SCREEN SEAT USHER TRAILER STAR COMEDY DRAMA SOUNDTRACK CREDITS FILM
Water Words: RAIN RIVER LAKE OCEAN WAVE DROP STREAM SPRING FOUNTAIN POND SPLASH STEAM
Kinds of Boats: CANOE KAYAK YACHT FERRY SAILBOAT BARGE RAFT TUGBOAT GONDOLA LINER DINGHY SCHOONER
Happy Words: JOY SMILE LAUGH CHEER DELIGHT GLEE BLISS HOPE CALM PEACE WARMTH GRIN
Kind Words: THANKS PLEASE SORRY WELCOME KIND GENTLE CARING FRIEND HELP SHARE LOVE TRUST
Morning Routine: ALARM SHOWER COFFEE TOAST STRETCH DRESS BRUSH NEWS WALK PLAN SUNRISE BED
Fabrics: COTTON SILK WOOL LINEN DENIM VELVET TWEED SATIN LACE FLEECE CORDUROY CHIFFON
Musical Words: MELODY RHYTHM TEMPO CHORD NOTE SCALE TUNE HARMONY BEAT VERSE CHORUS SOLO
Around Town: BANK BAKERY CHURCH SCHOOL PARK LIBRARY CAFE SHOP STATION MARKET SQUARE BRIDGE
Lighthouse Keeper: BEACON LAMP TOWER ROCKS STORM WAVES SHIP KEEPER LOG STAIRS FOG BELL
Grandma's Kitchen: APRON ROLLINGPIN JAR JAM RECIPE PIE OVEN KETTLE SCALES TIN FLOUR LOVE
Nature Walk: PATH LEAF BIRD FLOWER STONE BROOK BRIDGE HILL BENCH FEATHER SQUIRREL BERRY
Things That Are Yellow: SUN LEMON BANANA CORN BUTTER DAISY CANARY CHEESE TAXI GOLD HONEY CHICK
Things That Are Green: GRASS LEAF FROG LIME MOSS PEA KIWI CLOVER EMERALD FERN PICKLE CELERY
Things That Are Blue: SKY SEA JEANS BLUEBERRY SAPPHIRE JAY WHALE ICE IRIS DENIM OCEAN NAVY
Home Comforts: PILLOW QUILT RUG CANDLE TEA SOFA HEARTH SLIPPERS BLANKET LAMP BOOKS CLOCK
Good Night: MOON STARS PILLOW DREAM SLEEP LULLABY BLANKET YAWN NIGHT OWL QUIET REST
Vintage Cars: ENGINE CHROME BUMPER WHEEL HORN HOOD TIRE GEARS PISTON CLASSIC DRIVE GARAGE
At the Fair: CAROUSEL FERRIS PRIZE TICKET CANDY BALLOON RIBBON PONY PIE CONTEST BAND CROWD""".splitlines()


def make(words, seed):
    rnd = random.Random(seed)
    for _ in range(800):
        g = [[None] * N for _ in range(N)]; pos = set(); ok = True
        for w in sorted(words, key=len, reverse=True):
            for _ in range(400):
                dr, dc = rnd.choice(DIRS)
                r = rnd.randrange(N - dr * (len(w) - 1)); c = rnd.randrange(N - dc * (len(w) - 1))
                cells = [(r + dr * i, c + dc * i) for i in range(len(w))]
                if all(g[a][b] in (None, w[i]) for i, (a, b) in enumerate(cells)):
                    for i, (a, b) in enumerate(cells): g[a][b] = w[i]; pos.add((a, b))
                    break
            else:
                ok = False; break
        if ok:
            for a in range(N):
                for b in range(N):
                    if g[a][b] is None: g[a][b] = rnd.choice("ABCDEFGHIKLMNOPRSTUWY")
            return g, pos
    raise SystemExit("nem fér el: " + " ".join(words))


def count(g, w):
    """Hányszor szerepel a szó a rácsban az engedélyezett irányokban (egyértelműség-ellenőrzés)."""
    n = 0
    for r in range(N):
        for c in range(N):
            for dr, dc in DIRS:
                if r + dr * (len(w) - 1) < N and c + dc * (len(w) - 1) < N and all(g[r + dr * i][c + dc * i] == ch for i, ch in enumerate(w)):
                    n += 1
    return n


CSS = """
.wsg{border-collapse:collapse;margin:0 auto .2in;border:3px solid #111}
.wsg td{width:.5in;height:.5in;text-align:center;vertical-align:middle;font-size:22pt;font-weight:700;border:none;padding:0;font-family:'DejaVu Sans Mono',monospace}
.wl{columns:3;font-size:15pt;line-height:1.65;font-weight:600}
.hd{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #111;margin-bottom:.22in;padding-bottom:.05in}
.hd .n{font-size:12pt;font-weight:700;letter-spacing:.08em}
.hd h2{margin:0;font-size:24pt}
.ans{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:.16in;flex:1}
.ans .t{font-size:10pt;font-weight:700;margin-bottom:3px}
.mg{border-collapse:collapse;border:1.5px solid #111}
.mg td{width:.22in;height:.2in;text-align:center;vertical-align:middle;font-size:9pt;border:none;padding:0;color:#999;font-family:'DejaVu Sans Mono',monospace}
.mg td.h{background:#d4d4d4;color:#000;font-weight:800}
"""


def main():
    themes = [(t.split(":")[0].strip(), t.split(":")[1].split()) for t in THEMES if t.strip()]
    assert len(themes) == 100, len(themes)
    names = [t for t, _ in themes]; assert len(set(names)) == 100
    for t, ws in themes:
        assert len(ws) == 12 and len(set(ws)) == 12 and all(len(w) <= N and w.isalpha() for w in ws), t
    K.CSS += CSS
    pages = [
        f"<div class='page center'><h1 style='font-size:40pt'>Large Print<br>Word Search<br>for Adults</h1><p class='sub' style='font-size:15pt'>100 relaxing puzzles with big, easy-to-read letters · answers included</p>"
        "<div class='box' style='width:5in;margin-top:.5in;font-size:14pt'><b>This book belongs to:</b><div class='line'></div></div></div>",
        "<div class='page'><h2>How to play</h2><p style='font-size:15pt;line-height:1.6'>Find each word from the list in the grid. Words run <b>left to right</b>, <b>top to bottom</b> or <b>diagonally down</b>. "
        "They never run backwards. Circle each word you find and tick it off the list.</p>"
        "<div class='box' style='font-size:14pt;line-height:1.55;margin-top:.2in'><b>Tips</b><br>Start with the longest words. Look for unusual letters like K, Y or Z. "
        "Take a break and come back: fresh eyes find words faster. All answers are at the back of the book.</div>"
        "<div style='margin-top:auto' class='sub'>Copyright © 2026 AureliaVenn. All rights reserved. Designed by our small shop, AureliaVenn, with the help of AI tools. "
        "No part of this book may be reproduced for resale.</div></div>",
    ]
    sol = []
    for i, (theme, words) in enumerate(themes, start=1):
        g, pos = make(words, 1000 + i * 13)
        bad = [w for w in words if count(g, w) != 1]
        k = 0
        while bad:  # minden szó pontosan egyszer szerepeljen
            assert k < 200, (theme, bad)
            k += 1; g, pos = make(words, 1000 + i * 13 + k * 7919); bad = [w for w in words if count(g, w) != 1]
        sol.append((i, theme, g, pos))
        grid = "".join("<tr>" + "".join(f"<td>{ch}</td>" for ch in row) + "</tr>" for row in g)
        wl = "".join(f"<div>☐ {w.title()}</div>" for w in sorted(words))
        pages.append(f"<div class='page'><div class='hd'><h2>{theme}</h2><span class='n'>PUZZLE {i}</span></div><table class='wsg'>{grid}</table><div class='wl'>{wl}</div>{K.foot(f'{i}')}</div>")
    for s in range(0, 100, 6):
        cells = ""
        for i, theme, g, pos in sol[s:s + 6]:
            mg = "".join("<tr>" + "".join(f"<td class='{'h' if (a, b) in pos else ''}'>{g[a][b]}</td>" for b in range(N)) + "</tr>" for a in range(N))
            cells += f"<div><div class='t'>{i}. {theme}</div><table class='mg'>{mg}</table></div>"
        pages.append(f"<div class='page'><div class='hd'><h2>Answers</h2><span class='n'>{s + 1}–{min(s + 6, 100)}</span></div><div class='ans'>{cells}</div></div>")
    K.paros_vege(pages)
    out = K.KDP / SLUG / "tmp" / "interior.html"; K.html(pages, out)
    n = K.render(out, K.KDP / SLUG / "interior.pdf")
    meta = {"slug": SLUG, "pages": n, "title": TITLE,
            "sub": "100 Relaxing Puzzles with Big, Easy-to-Read Letters for Seniors and Adults – Answers Included",
            "price": "8.99", "color": "#2F5D7C", "cover_sub": "100 relaxing puzzles · extra large letters · answers included"}
    (K.KDP / SLUG / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    print("puzzles 100, pages", n)


if __name__ == "__main__":
    main()
