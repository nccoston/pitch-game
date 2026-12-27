/* PITCH - shared declarations.
 * The engine, verbs and interface are Brij and the Long Wave's, unchanged
 * (interface scaffolding adapted from ScummC's OpenQuest example, GPL-2.0,
 * Alban Bedel / Gerrit Karius). The three rooms are new.
 */

// The nine Fate-of-Atlantis verbs
verb Give,   Open,   Close;
verb PickUp, LookAt, TalkTo;
verb Use,    Push,   Pull;

verb WalkTo, WalkToXY;

// pseudo verbs used as object callbacks
verb UsedWith;
verb InventoryObject;
verb Icon, Preposition, SetBoxes;
// sent to a person's object when something is given to them (objB is the item)
verb GivenTo;

bit verbsOn, cursorOn, cursorLoaded;
int sntcVerb, sntcObjA, sntcObjADesc, sntcObjB, sntcObjBDesc;
int* invObj;

// The sentence line
verb SntcLine;

// Inventory slots and arrows
verb invSlot0 @ 100, invSlot1 @ 101, invSlot2 @ 102, invSlot3 @ 103,
     invSlot4 @ 104, invSlot5 @ 105, invSlot6 @ 106, invSlot7 @ 107;
verb invUp, invDown;
// the picture of the panel itself, behind the nine verbs
verb backgroundVerb;
int invOffset;
#define INVENTORY_COL   4
#define INVENTORY_LINE  2
#define INVENTORY_SLOTS (INVENTORY_COL*INVENTORY_LINE)

// Interface colours (fixed palette slots, see tools/gfx.py)
#define VERB_COLOR       15
#define VERB_HI_COLOR    6
#define VERB_DIM_COLOR   11
#define VERB_BACK_COLOR  13
#define SNTC_COLOR       9

// Object classes
class Openable, Pickable, Person;
// Low: the assistant goes down on one knee to reach it. NoHands: no reaching
// at all (ways out, and things whose own script moves the assistant).
// Paper: something in the pockets that is held up to be read.
// Front: a small thing that lies in front of somebody.
class Low, NoHands, Paper, Front;

// Preposition inserted between verb and second object ("to", "with")
char *sntcPrepo;

// actor -> object mapping for actors that respond to verbs
int *actorObject;

// actor -> 1 while a script holds them in a pose (see ResRoom::pose)
int *posed;

// The player's extra animations (costumes/assistant.scost), for ResRoom::pose
#define BRIJ_REACH      6
#define BRIJ_REACH_UP   7
#define BRIJ_CROUCH     8
#define BRIJ_REACH_BACK 9
#define BRIJ_READ       10
#define BRIJ_STARTLED   11
#define BRIJ_CLIMB      12
#define BRIJ_PUSH       13
#define BRIJ_PULL       14
#define BRIJ_STRIKE     15
#define BRIJ_SING       16
// The cat's (costumes/cat.scost)
#define CAT_SLEEP       6
#define CAT_SIT         7
#define CAT_CROUCH      8
#define CAT_SPRING      9
#define CAT_DROP        10
#define CAT_LAND        11
// animateActor numbers the engine gives a meaning to
#define ANIM_WALK       2
#define ANIM_STAND      252
#define FACE_WEST       248
#define FACE_EAST       249
#define FACE_SOUTH      250
#define FACE_NORTH      251

// Actors. The player is the junior assistant; for now the assistant wears
// Brij's costume (see Actors::setupActors).
actor brij;
#define BRIJ_TALK_COLOR 6
// The studio cat, asleep on the storyboard table
actor cat;
#define CAT_COLOR       10

// ---------------------------------------------------------------- story state
// The puzzle is one chain. gStep says how far along it the player is:
//   0  nothing yet
//   1  has the costume sketch and the publicity photo
//   2  has made the character sheet
//   3  the cat has left the storyboard table
//   4  the four panels are filled in
//   5  has the frames
//   6  the picture has been shown
int gStep;
bit gotSketch, gotPhoto, gotWool, madeSheet, catGone, wallFilled, gotFrames, shown;

// set by a boot parameter to skip the opening lines (scummvm -b 1)
bit skipIntro;
// which room the assistant has just left: 0 at the start, 1 the wardrobe,
// 2 the story department, 3 the screening room
int fromRoom;

// ------------------------------------------------------------------ autoplay
// scummvm -b 1001 plays the game by itself (see main). Every room has a
// selfTest script that does what a player would; these are the waits they share.
int gTest;
#define T_SETTLE delay(40); do breakScript() while(isScriptRunning(VAR_SENTENCE_SCRIPT) || !cursorOn || !verbsOn || VAR_HAVE_MSG)

// Rooms
room Wardrobe;
room Story;
room Screening;
room EndCard;

// Music and ambience that should keep looping (0 for none)
int musicSnd, ambienceSnd;

// Scripts, sounds and fonts live here; nobody ever walks into it.
//
// In Brij this room is pinned to number 26 (and Verbs to 13), because the
// game runs in ScummVM disguised as Day of the Tentacle and ScummVM carries
// fixes for that game that fire when rooms 13 and 26 are entered. This game
// has eight rooms, so no room has either number and nothing is pinned: a pin
// past the last room makes a file ScummVM cannot open. If the game ever grows
// past twelve rooms, pin them as Brij's common.sch and verbs.sch do.
room ResRoom {
    // ScummVM also sets bit variable 352 as that game starts (its copy
    // protection). This one exists so that there are that many: see main.
    bit dottPad @ 359;

    chset chtest;
    chset dialogCharset;

    sound doorSnd;
    sound pickupSnd;
    sound clickSnd;
    sound catSnd;
    sound rainSnd;
    sound projectorSnd;
    sound lotMusic;
    sound filmMusic;
    sound endMusic;

    script playMusic(int snd);
    script playAmbience(int snd);
    script fadeIn();
    script blackOut();
    script hint(int who);
    script step(int n);
    script captionAt(int y);
    script pose(int who, int anim);
    script tap(int anim, int ticks);
    script handsOn(int vrb, int objA, int objB);
    script overhead();
    script enterPlace();
    script goRoom(int dest);
    script throughDoor(int x, int y, int dest);

    script inputHandler(int area, int cmd, int btn);
    script keyboardHandler(int key);
    script inventoryHandler(int obj);
    script showCursor();
    script hideCursor();
    script mouseWatch();
    script defaultAction(int vrb, int objA, int objB);
    script quit();
}
