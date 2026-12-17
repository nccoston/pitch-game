"""Where things are in the three rooms, in room pixels (320x144).

One place for every rectangle the art tool and the room scripts must agree on.
Object x, y, w and h are multiples of 8, as the engine wants. If a number
changes here, change the same number in the room's .scc file.
"""

# The wardrobe department: three things to take. (x, y, w, h)
WARDROBE_ITEMS = {
    "sketch": (56, 48, 24, 32),     # pinned to the mannequin
    "photo":  (168, 48, 24, 24),    # tucked in the mirror frame
    "wool":   (224, 96, 24, 24),    # on top of the sewing basket
}

# The story department: the storyboard wall and its four panels.
WALL = (88, 16, 144, 56)
PANELS = [(92, 28, 32, 18), (126, 28, 32, 18), (160, 28, 32, 18), (194, 28, 32, 18)]
# Reveal one: the four frames laid over the whole picture, two by two.
CLOSE_W, CLOSE_H = 120, 68
CLOSE_AT = [(36, 2), (164, 2), (36, 74), (164, 74)]

# The screening room: the screen on the wall, and the picture filling the view.
SCREEN = (88, 24, 96, 56)       # inside the white of the painted screen
BIG = (32, 0, 256, 144)           # 16:9 in the middle of the picture, black either side
STILLS = 8

# Colours. Every room has 112 of its own (slots 16-127). Where the film is
# shown, some of those are set aside for the film, so that its greys (or a
# later version's colours) are clean and so that the room can be dimmed
# without dimming the screen.
STORY_FILM = 32                   # the last 32 room slots: 96-127
SCREEN_FILM = 48                  # the last 48 room slots (80-127), plus 160-191: 80 colours

# Walk boxes: the open floor along the front of each room.
BOXES = {
    "wardrobe":  [{"name": "floor", "pts": [(24, 120), (304, 120), (304, 140), (24, 140)]}],
    "story":     [{"name": "floor", "pts": [(16, 112), (304, 112), (304, 140), (16, 140)]}],
    # stops short of the projector, which stands on the floor
    "screening": [{"name": "floor", "pts": [(16, 116), (224, 116), (224, 140), (16, 140)]}],
}
# Where the assistant stands in the preview pictures
STAND = {"wardrobe": (150, 128), "story": (60, 126), "screening": (60, 126)}

# The cat: how tall it sits, in room pixels, and the size of its pictures.
CAT_SIT_HEIGHT = 18
CAT_W, CAT_H = 48, 32
