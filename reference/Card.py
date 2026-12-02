import datetime

from reference.card_reference import *

# generic card class
class Card:
    def __init__(
        self,
        password: int | str, # the unique number to identify each card, if the card does not have an integer password, use their full card name instead
        forbidden_limited_status: ForbiddenLimitedStatus | None, # if none, represents card can be played at 3
        name: str,
        card_text: str,
        release_date: datetime.date | None,
        available_set: list,
        related_card: list
    ):
        self.password = password
        self.forbidden_limited_status = forbidden_limited_status
        self.name = name
        self.filename = self.name_to_filename()
        self.card_text = card_text
        self.release_date = release_date
        self.available_set = available_set
        self.related_card = related_card

    # convert the card name to a valid file name
    # basically remove all special character, just in case
    # e.g.  Maxx "C" -> Maxx_C
    #       Maliss <Q> White Binder -> Maliss_Q_White_Binder
    #       Purrelyeap!? -> Purrelyeap
    # who named these cards...
    # very cool name but...
    def name_to_filename(self):
        filename = ""
        for char in self.name:
            # in Windows, file name is not case sensitive by default
            # you may accidentally convert:
            # 1. Rai-Mei
            # 2. Raimei
            # into RaiMei.json and Raimei.json
            # but they will be treated as same file by Windows (same characters, even though different case)
            # so, for every character that is not alphabet, instead of removing it, just convert it to '_'
            if (char.isalnum()):
                # if the character is alphabet or numeric (safe to save)
                filename += char
            else:
                # else, replace it with '_'
                filename += '_'

        return filename

# monster card type
class MonsterCard(Card):
    def __init__(
        self,
        # inherited
        password: int | str,
        forbidden_limited_status: ForbiddenLimitedStatus | None,
        name: str,
        card_text: str,
        release_date: datetime.date | None,
        available_set: list,
        related_card: list,
        # extended
        attribute: MonsterAttributes,
        attack: int | str,
        defense: int | str | None,
        monster_type: MonsterTypes,
        monster_card_type: int # the bit combination that represents the monster card types
    ):
        super().__init__(
            password = password,
            forbidden_limited_status = forbidden_limited_status,
            name = name,
            card_text = card_text,
            release_date = release_date,
            available_set = available_set,
            related_card = related_card
        )
        self.attribute = attribute
        self.attack = attack
        self.defense = defense
        self.monster_type = monster_type
        self.monster_card_type = monster_card_type

class NonLinkMonsterCard(MonsterCard):
    def __init__(
        self,
        # inherited
        password: int | str,
        forbidden_limited_status: ForbiddenLimitedStatus | None,
        name: str,
        card_text: str,
        release_date: datetime.date | None,
        available_set: list,
        related_card: list,
        attribute: MonsterAttributes,
        attack: int | str,
        defense: int | str | None,
        monster_type: MonsterTypes,
        monster_card_type: int, # the bit combination that represents the monster card types
        # extended
        level_rank_type: LevelRankTypes,
        level_rank_rating: int
    ):
        super().__init__(
            password = password,
            forbidden_limited_status = forbidden_limited_status,
            name = name,
            card_text = card_text,
            release_date = release_date,
            available_set = available_set,
            related_card = related_card,
            attribute = attribute,
            attack = attack,
            defense = defense,
            monster_type = monster_type,
            monster_card_type = monster_card_type
        )
        self.level_rank_type = level_rank_type
        self.level_rank_rating = level_rank_rating

class LinkMonsterCard(MonsterCard):
    def __init__(
        self,
        # inherited
        password: int | str,
        forbidden_limited_status: ForbiddenLimitedStatus | None,
        name: str,
        card_text: str,
        release_date: datetime.date | None,
        available_set: list,
        related_card: list,
        attribute: MonsterAttributes,
        attack: int | str,
        # link monster don't have defense
        # defense: int | str | None,
        monster_type: MonsterTypes,
        monster_card_type: int, # the bit combination that represents the monster card types
        # extended
        link_rating: int,
        link_arrow: int # the bit combination that represents the link arrows direction
    ):
        super().__init__(
            password = password,
            forbidden_limited_status = forbidden_limited_status,
            name = name,
            card_text = card_text,
            release_date = release_date,
            available_set = available_set,
            related_card = related_card,
            attribute = attribute,
            attack = attack,
            defense = None,
            monster_type = monster_type,
            monster_card_type = monster_card_type
        )
        self.link_rating = link_rating
        self.link_arrow = link_arrow

class PendulumMonsterCard(NonLinkMonsterCard):
    def __init__(
        self,
        # inherited
        password: int | str,
        forbidden_limited_status: ForbiddenLimitedStatus | None,
        name: str,
        card_text: str,
        release_date: datetime.date | None,
        available_set: list,
        related_card: list,
        attribute: MonsterAttributes,
        attack: int | str,
        defense: int | str | None,
        monster_type: MonsterTypes,
        monster_card_type: int, # the bit combination that represents the monster card types
        level_rank_type: LevelRankTypes,
        level_rank_rating: int,
        # extended
        pendulum_effect: str,
        pendulum_scale: int
    ):
        super().__init__(
            password = password,
            forbidden_limited_status = forbidden_limited_status,
            name = name,
            card_text = card_text,
            release_date = release_date,
            available_set = available_set,
            related_card = related_card,
            attribute = attribute,
            attack = attack,
            defense = defense,
            monster_type = monster_type,
            monster_card_type = monster_card_type,
            level_rank_type = level_rank_type,
            level_rank_rating = level_rank_rating
        )
        self.pendulum_effect = pendulum_effect
        self.pendulum_scale = pendulum_scale

# spell & trap card
class NonMonsterCard(Card):
    def __init__(
        self,
        # inherited
        password: int | str,
        forbidden_limited_status: ForbiddenLimitedStatus | None,
        name: str,
        card_text: str,
        release_date: datetime.date | None,
        available_set: list,
        related_card: list,
        # extended
        spell_trap_type: SpellTrapTypes,
        icon: SpellTrapIcons
    ):
        super().__init__(
            password = password,
            forbidden_limited_status = forbidden_limited_status,
            name = name,
            card_text = card_text,
            release_date = release_date,
            available_set = available_set,
            related_card = related_card
        )
        self.spell_trap_type = spell_trap_type
        self.icon = icon

# supporting information
# i.e. if an attribute value can be convert from integer representation to string and vice versa
# e.g.  "release_date" : "2007-11-23" -> 1195776000 (epoch in seconds)
#       "attribute" : "LIGHT" -> 11
# a dictionary, in the format of "class attribute name" : "original enum"
# the enum's values are always unique, e.g. MONSTER_ATTRIBUTES has "DARK", "LIGHT", their values are 12, 11 respectively
# python dict is insertion ordered, so we can reverse search the key name by value (assume that there is no duplicate)
# reference: https://stackoverflow.com/a/39980744/21952784
CARD_CONVERTABLE_ATTRIBUTES = {
    "forbidden_limited_status" : ForbiddenLimitedStatus, # remember forbidden and limited status has number as key and string as value
    "release_date" : "epoch", # special case, release date convert to int epoch representation, not enum
    "related_card" : "password", # special case, list of related cards can be converted into their password representation (if the related card does not have a password e.g. Obelisk, then it is substitute by their real name)
    "spell_trap_type" : SpellTrapTypes,
    "icon" : SpellTrapIcons,
    "attribute" : MonsterAttributes,
    "monster_type" : MonsterTypes,
    "monster_card_type" : MonsterCardTypes, # special case, convert from list of string to integer representation (binary format, with the value in the enum)
    "level_rank_type" : LevelRankTypes,
    "link_arrow" : LinkArrows # special case, convert from list of string to integer representation, just like monster card type
}
