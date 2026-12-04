# Yu-Gi-Oh database extractor
A simple Python program that helps to extract card information (TCG, English) from the [official Yu-Gi-Oh! database](https://www.db.yugioh-card.com/yugiohdb/card_search.action?wname=CardSearch). The program retrieves the card information and save each card in an individual JSON files.  
Some information that may be missing or not displayed at the official database are retrieved from other websites:
- Card password: Retrieved from [Yugipedia](https://yugipedia.com/wiki/Yugipedia) with its [API](https://yugipedia.com/wiki/Yugipedia:API)  
- Card images: Retrieved from [YGOPRODeck](https://ygoprodeck.com/) with its [API](https://ygoprodeck.com/api-guide/)  

Last updated: 4/12/2026; Available cards: 14101

## Card information
You can download the JSON file that contain the cards information at:  
(compact all cards into a single file)
- [Default version](card_information/card_information.json)
- [With integer representation](card_information/card_information_int.json)

If you want to have each card being an individual JSON file, you can check out the [downloading zip](#downloading-zip).  
Check out the [section below](#different-versions) to see what is the difference between the two versions.

## Downloading zip
You can download all the extracted cards' JSON files with the zip:
- [Default version](card_information/individual_card.zip)
- [With integer representation](card_information/individual_card_int.zip)  

The zip file will extract into a folder containing a list of JSON files that represent each individual cards. E.g. "Sky_Striker_Ace___Azalea_Temperance.json", "Arahime_the_Manifested_Mikanko.json".  
To prevent file naming issues, all special characters and spaces are converted into "_".   
Visit the [section below](#different-versions) to see what is the difference between the two versions.

## Card images
The card images are available in the following directory:
- [Full version](card_image/full/)  
- [Cropped version](card_image/cropped/)  

Unfortunately, currently directly downloading a zip file for images is not possible due to the file size. (so if you would like to download the images, you would need to [download the repository as a zip file](https://github.com/LauYewHang/yugioh-database-extractor/archive/refs/heads/master.zip))  

Some card images may be missing due to not available in YGOPRODeck (mostly related to prize cards such as " Legendary Dragon of White"). You can check which card images are currently missing at: [documentation log](docs/log.txt)  
Last update: 4/12/2026; Available card images: 14057 of 14101

## Different versions
There exists two version of the output:  
- `individual_card/`
- `indiviual_card_int/`  
The difference between the two versions is how they store some card information for better optimization. (mostly useful if you would like to do use the data in your own program)  

### "individual_card"
**individual_card** is the default version where it stores cards' information in a way that it is easily comprehensible by reading directly.  
E.g.  

<details open>
<summary> <strong> Maliss &lt;Q&gt; White Binder </strong> </summary>  

```json
{
    "password": 95454996,
    "forbidden_limited_status": "Forbidden",
    "name": "Maliss <Q> White Binder",
    "filename": "Maliss__Q__White_Binder",
    "card_text": "2+ monsters, including a \"Maliss\" monster\nIf this card is Special Summoned: You can target up to 3 cards in any GY(s); banish them. During your Main Phase: You can Set 1 \"Maliss\" Trap from your Deck or GY. If this card is banished: You can pay 900 LP; Special Summon it, then you can draw 1 card. You can only use each effect of \"Maliss <Q> White Binder\" once per turn.",
    "release_date": "2024-12-06",
    "available_set": [
        "CROSSOVER BREAKERS",
        "2025 MEGA-PACK TIN"
    ],
    "related_card": [
        "Maliss <C> GWC-06",
        "Maliss <C> MTP-07",
        "Maliss <C> TB-11",
        "Maliss <P> Chessy Cat",
        "Maliss <P> Dormouse",
        "Maliss <P> March Hare",
        "Maliss <P> White Rabbit",
        "Maliss <Q> Hearts Crypter",
        "Maliss <Q> Red Ransom",
        "Maliss in the Mirror",
        "Maliss in Underground"
    ],
    "attribute": "DARK",
    "attack": 2300,
    "defense": null,
    "monster_type": "Cyberse",
    "monster_card_type": [
        "Link",
        "Effect"
    ],
    "link_rating": 3,
    "link_arrow": [
        "Top-Center",
        "Middle-Right",
        "Middle-Left"
    ]
}
```
</details>

### "individual_card_int"
**individual_card_int** version stores card information such as `link arrow direction` and `monster card type` with integer representation in a way that they can be easily compared / check equality during the programming process. Other values such as `monster attribute` and `monster type` are also converted into integer, so that they can be easily identify in a program by using Enumerator. For more detail explanation, kindly visit the [documentation](docs/) for extra info.  
E.g.  

<details open>
<summary> <strong> Zenna's Deceiving Doll Maidens </strong> </summary>

```json
{
    "password": 7594154,
    "forbidden_limited_status": 1,
    "name": "Zenna's Deceiving Doll Maidens",
    "filename": "Zenna_s_Deceiving_Doll_Maidens",
    "card_text": "2+ Effect Monsters\nYou can also use 1 monster in your hand as material to Link Summon this card. You can only use each of the following effects of \"Zenna's Deceiving Doll Maidens\" once per turn. If this card is Link Summoned: You can send 1 monster from your Deck to the GY, or if all materials used for its Link Summon were monsters you controlled, you can send 1 monster from your Extra Deck instead. During your next Standby Phase after this card was sent from the field to the GY: You can add 1 monster from your GY to your hand.",
    "release_date": 1783008000,
    "available_set": [
        "CHAOS ORIGINS"
    ],
    "related_card": [],
    "attribute": 12,
    "attack": 0,
    "defense": null,
    "monster_type": 7,
    "monster_card_type": 8194,
    "link_rating": 5,
    "link_arrow": 94
}
```

Notice how the `link_arrow` has value `94` instead of a list of string: `["Middle-Right", "Middle-Left", "Bottom-Right", "Bottom-Center", "Bottom-Left"]`. And the `monster_card_type` has value `8194` instead of a list of string: `["Link", "Effect"]`. The `release_date` is also being represented by epoch time.

</details>

<details>  
<summary> <strong> Sky Striker Mobilize - Engage! </strong> </summary>

```json
{
    "password": 63166095,
    "forbidden_limited_status": 3,
    "name": "Sky Striker Mobilize - Engage!",
    "filename": "Sky_Striker_Mobilize___Engage_",
    "card_text": "If you control no monsters in your Main Monster Zone: Add 1 \"Sky Striker\" card from your Deck to your hand, except \"Sky Striker Mobilize - Engage!\", then, if you have 3 or more Spells in your GY, you can draw 1 card.",
    "release_date": 1527177600,
    "available_set": [
        "BATTLES OF LEGEND: HERO'S REVENGE",
        "BATTLES OF LEGEND: MONSTROUS REVENGE",
        "2019 GOLD SARCOPHAGUS TIN MEGA PACK",
        "DARK SAVIORS",
        "MAGNIFICENT MONSTERS",
        "LEGENDARY MODERN DECKS 2026",
        "MAGNIFICENT MAVENS",
        "LEGENDARY MODERN DECKS 2026 - bonus card",
        "QUARTER CENTURY BONANZA"
    ],
    "related_card": [
        96084564,
        17217034,
        20357457,
        25072579,
        34456146,
        96795312,
        22790910,
        98462037,
        56741506,
        63013339,
        8491308,
        63288573,
        12421694,
        26077387,
        37351133,
        90673288,
        75147529,
        76072561,
        50005218,
        99550630,
        25955749,
        46271408,
        21623008,
        61151074,
        25733157,
        52340444,
        51227866,
        98338152,
        24010609,
        97616504,
        9726840,
        34433770,
        33331231,
        23530726
    ],
    "spell_trap_type": 1,
    "icon": 20
}
```

Notice how the `spell_trap_type` has a value of `1` instead of string `Spell`. And how the list of `related_card` stores the card representation by their `password` instead of card name.

</details>

If you only wish to retrieve the card information and use the information directly, using [individual_card](card_information/individual_card.zip)'s version should suit you the best.  

## Manually running the code
You can manually download the repository and run the Python code yourself by:
Install all the necessary library:  
`pip install -r requirements.txt`  
Run the [extractor.py](extractor.py) main program:  
`python3 extractor.py`  
The program should automatically extract the information from the [official Yu-Gi-Oh! database](https://www.db.yugioh-card.com/yugiohdb/card_search.action?wname=CardSearch) and [Yugipedia](https://yugipedia.com/wiki/Yugipedia), then write the results into the a folder `individual_card`. After finishing extracting the card information, it will download the full card image from [YGOPRODeck](https://ygoprodeck.com/).  

## Author's note
Any poor performance and unoptimization of this program is all due to I am too stupid, or too tired to change the stuff when I only realized I should not be doing that after I wrote 500 lines of code. Also I wrote this thingy in the heat of passion, when I should be doing my school assignments.  
For any suggestions, questions, or anything else, feel free to contact me on:  
- [Discord](https://discord.com/users/1225424004630974496): sunshinetsu0411 (let me know you come from GitHub)
- [Email](yewhang2004@gmail.com): yewhang2004@gmail.com  

Thanks for stopping by to visit this hot mess <3  

Today is 4/12/2026 and I saw someone said Konami is releasing a Pendulum Link monster. KONAMI PLEASE DON'T, I DON'T WANT TO REWRITE THE CARD CLASS AGAIN.
