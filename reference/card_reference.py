from enum import Enum

# available filters for the cards
CARD_TYPES = [
    "Monster",
    "Spell",
    "Trap"
]

# monster card
MONSTER_ATTRIBUTES = [
    "DARK",
    "LIGHT",
    "EARTH",
    "WATER",
    "FIRE",
    "WIND",
    "DIVINE"
]

MONSTER_TYPES = [
    "Spellcaster",
    "Dragon",
    "Zombie",
    "Warrior",
    "Beast-Warrior",
    "Beast",
    "Winged Beast",
    "Fiend",
    "Fairy",
    "Insect",
    "Dinosaur",
    "Reptile",
    "Fish",
    "Sea Serpent",
    "Aqua",
    "Pyro",
    "Thunder",
    "Rock",
    "Plant",
    "Machine",
    "Psychic",
    "Divine-Beast",
    "Wyrm",
    "Cyberse",
    "Illusion"
]

MONSTER_CARD_TYPES = [
    "Normal",
    "Effect",
    "Ritual",
    "Fusion",
    "Synchro",
    "Xyz",
    "Toon",
    "Spirit",
    "Union",
    "Gemini",
    "Tuner",
    "Flip",
    "Pendulum",
    "Link"
]

MINIMUM_LEVEL_RANK = 0
MAXIMUM_LEVEL_RANK = 13

MINIMUM_PENDULUM_SCALE = 0
MAXIMUM_PENDULUM_SCALE = 13

MINIMUM_LINK = 0
MAXIMUM_LINK = 6

# link arrows direction (follow the orientation from official db)
#   7   8   9
#   4   -   6
#   1   2   3
LINK_ARROW_DIRECTION = [
    "Bottom-Left",
    "Bottom-Center",
    "Bottom-Right",
    "Middle-Left",
    "Middle-Right",
    "Top-Left",
    "Top-Center",
    "Top-right"
]

# spell and trap card
SPELL_TRAP_ICONS = [
    "Equip",
    "Field",
    "Quick-Play",
    "Ritual",
    "Continuous",
    "Counter",
    "Normal"
]

###########################################################################
# supporting data
# some information, such as the "DARK" attribute is referenced as value 12 in the yugioh database
# this section create list that help map enum name with their respective value
MONSTER_ATTRIBUTES_VALUE = [
    12,
    11,
    15,
    13,
    14,
    16,
    17
]

MONSTER_TYPES_VALUE = [
    18,
    1,
    2,
    15,
    12,
    11,
    16,
    3,
    17,
    10,
    9,
    20,
    8,
    5,
    14,
    4,
    19,
    6,
    13,
    7,
    21,
    22,
    26,
    27,
    34
]

MONSTER_CARD_TYPES_VALUE = [
    0,
    1,
    3,
    2,
    9,
    10,
    4,
    5,
    6,
    7,
    8,
    14,
    15,
    17
]

SPELL_TRAP_ICONS_VALUE = [
    23,
    22,
    25,
    26,
    24,
    21,
    20
]

# the div class string constant used for representing forbidden & limited status (at the website)
# e.g.  "limited_type_1" -> forbidden
#       "limited_type_2" -> limited
#       "limited_type_3" -> semi-limited
FORBIDDEN_LIMITED_DIV_CLASS = "limited_type_"

###########################################################################
# create enum for each filter
CardTypes = Enum("CardTypes", CARD_TYPES)

# enum with the name repect to the value used by yugioh database
# lcMA: create a list comprehension of of monster attribute seperately before calling Enum(),
# so that Enum() register the MonsterAttributes as an enum type instead of a variable
lcMA = [(MONSTER_ATTRIBUTES[index], MONSTER_ATTRIBUTES_VALUE[index]) for index in range(len(MONSTER_ATTRIBUTES))]
MonsterAttributes = Enum("MonsterAttributes", lcMA)
lcMT = [(MONSTER_TYPES[index], MONSTER_TYPES_VALUE[index]) for index in range(len(MONSTER_TYPES))]
MonsterTypes = Enum("MonsterTypes", lcMT)
lcSTI = [(SPELL_TRAP_ICONS[index], SPELL_TRAP_ICONS_VALUE[index]) for index in range(len(SPELL_TRAP_ICONS))]
SpellTrapIcons = Enum("SpellTrapIcons", lcSTI)

# for monster card type, there can be multiple: e.g. Synchro + Pendulum + Effect
# thus, instead of making a list, gives each enum a binary representation
# e.g.  normal = 0b00001    (decimal 1)
#       effect = 0b00010    (decimal 2)
#       ritual = 0b00100    (decimal 4)
#       fusion = 0b01000    (decimal 8)
# so for a ritual effect monster, can do bitwise or operator: effect | ritual = 0b00110
lcMCT = [(MONSTER_CARD_TYPES[index], 2**index) for index in range(len(MONSTER_CARD_TYPES))]
MonsterCardTypes = Enum("MonsterCardTypes", lcMCT)

# map the enum name with the value used in the official database
lcMCTdb = [(MONSTER_CARD_TYPES[index], MONSTER_CARD_TYPES_VALUE[index]) for index in range(len(MONSTER_CARD_TYPES))]
MonsterCardTypes_db = Enum("MonsterCardTypes_db", lcMCTdb)

###########################################################################
# miscellaneous enum for easier classify
# level or rank enum
LevelRankTypes = Enum("LevelRankType", ["Level", "Rank"])

# link arrow enum, also apply bitwise operator
# according to the yugioh database, link arrow classify as following direction:
#   7   8   9
#   4   -   6
#   1   2   3
availableLinkIndex = [index for index in range(1, 10) if index != 5]
# the link arrow has bit start with integer 2 instead of 1
# i.e. first value is 0b10 instead of 0b1 since the lowest link is 1 (2**1 = 2)
lcLAdb = [(str(index), 2**(index)) for index in availableLinkIndex]
LinkArrows_db = Enum("LinkArrows_db", lcLAdb)
# link arrow enum for displaying text instead of integer representation
lcLA = [(LINK_ARROW_DIRECTION[index], lcLAdb[index][-1]) for index in range(len(lcLAdb))]
LinkArrows = Enum("LinkArrows", lcLA)

# spell or trap enum
SpellTrapTypes = Enum("SpellTrapTypes", ["Spell", "Trap"])

# forbidden & limited enum
# according to the div class of "forbidden_limited_ber"
# use string int as the key and string as the value,
# sinc the yugioh database has limited_type_1 as forbidden, limited_type_2 as limited,
# so you extract the number as key, and later save it to JSON with the enum value
ForbiddenLimitedStatus = Enum("ForbiddenLimitedStatus", [("1", "Forbidden"), ("2", "Limited"), ("3", "Semi-limited")])
