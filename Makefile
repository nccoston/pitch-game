# PITCH - build the game with ScummC. (Brij and the Long Wave's Makefile, with this game's rooms.)
#
#   make          -> brij.000 / brij.001 / brij.sou   (plain ScummC game)
#   make tentacle -> tentacle.* + monster.sou         (masked as DOTT so stock ScummVM runs it)
#   make art      -> rebuild every graphic from paintings/ and pack/$(PACK)   (PACK=sample)
#   make greybox  -> write flat placeholder art into paintings/ and pack/sample
#   make clean

SCUMMC ?= $(HOME)/scumm/scummc
BIN    ?= $(SCUMMC)/build.Mac-5078/arm64-darwin-clang-21.0.0-release

SCC  = $(BIN)/scc
SLD  = $(BIN)/sld
COST = $(BIN)/cost
CHAR = $(BIN)/char

SCC_FLAGS = -V 6 -I $(SCUMMC)/include -I . -R .

SRCS = common.scc verbs.scc actors.scc inventory.scc wardrobe.scc story.scc screening.scc
OBJS = $(SRCS:.scc=.roobj)
CHARS = talk.char ui.char
SOUNS = door.soun pickup.soun click.soun cat.soun rain.soun projector.soun \
        lot_night.soun film_score.soun end_theme.soun
PACK ?= sample
SOUN = $(BIN)/soun

all: brij.000

brij.000 brij.001 brij.sou: $(OBJS)
	$(SLD) -o brij $(OBJS)

tentacle.000 tentacle.001 tentacle.sou: $(OBJS)
	$(SLD) -o tentacle -key 0x69 $(OBJS)

# monster.sou only exists once the game has voice/sound resources
tentacle: tentacle.000 tentacle.001
	@[ -f tentacle.sou ] && cp tentacle.sou monster.sou || true

%.roobj: %.scc common.sch verbs.sch inventory.sch actors.sch pack.sch
	$(SCC) -o $@ $(SCC_FLAGS) $<

# extra dependencies: resources referenced at compile time
common.roobj: $(CHARS) $(SOUNS)
actors.roobj: assistant.cost cat.cost

assistant.cost: costumes/assistant.scost $(wildcard graphics/assistant/*.bmp)
	$(COST) -o assistant.cost -I costumes $<

cat.cost: costumes/cat.scost $(wildcard graphics/cat/*.bmp)
	$(COST) -o cat.cost -I costumes $<

%.soun: sounds/%.voc
	$(SOUN) -o $@ -voc $<

%.char: fonts/%.bmp
	$(CHAR) -ochar $@ -ibmp $<

art:
	python3 tools/font.py
	python3 tools/pitch.py $(PACK)

greybox:
	python3 tools/greybox.py

clean:
	rm -f *.roobj *.cost *_anim.sch *.char *.soun brij.000 brij.001 brij.sou tentacle.000 tentacle.001 tentacle.sou monster.sou

.PHONY: all tentacle art greybox clean
