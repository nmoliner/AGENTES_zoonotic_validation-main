# agent_rules/agent_values.py
# Definición de listas de valores permitidos para las reglas de validación de agentes zoonóticos.
# Estas constantes se usan en agent_config.py para mantener el código más limpio.

# Campylobacter

ZOONOSIS_PARAM_VALUE_CAMPYLOBACTER_NO_POSITIVE = "RF-00000042-MCG | Campylobacter"
MATRIX_VALUES_CAMPYLOBACTER = [
    "A021141A | food | Meat from broilers (Gallus gallus) - carcase – chilled",
]
SAMP_STAGE_VALUES_CAMPYLOBACTER = [
    "E311A | Slaughterhouse",
]
SAMP_TYPE_VALUES_CAMPYLOBACTER = [
    "S024A | food sample - neck skin",
]
SAMP_CONTEXT_VALUES_CAMPYLOBACTER = [
    "K034A | Surveillance – based on Regulation 2073",
]


SAMPLER_VALUES_CAMPYLOBACTER = [
    "CX07A | Official, based on Regulation 2019/627",
    "CX01A | Industry sampling",
]
PROG_SAMP_STRATEGY_VALUES_CAMPYLOBACTER = [
    "ST10A | Objective sampling",
]
SAMP_UNIT_VALUES_CAMPYLOBACTER = [
    "G203A | single (food/feed)",
]
SAMP_WEIGHT_VALUES_CAMPYLOBACTER = ["10"]
SAMP_WEIGHT_UNIT_VALUES_CAMPYLOBACTER = [
    "G148A | Gram",
]
ANMETHCODE_PREFIXES_CAMPYLOBACTER = [
    "F616A",
    "F834A",
    "F829A",
]
QUANTITY_VALUES_CAMPYLOBACTER = [
    "R111A | <=10",
    "R112A | >10 TO <=40",
    "R113A | >40 TO <=100",
    "R114A | >100 TO <=1000",
    "R115A | >1000 TO <=10000",
    "R116A | >10000",
    "R108A | <=1000",
    "R109A | >1000",
]
QUANTITY_GROUP_SEQUENCES_CAMPYLOBACTER = [
    [
        "R111A | <=10",
        "R112A | >10 TO <=40",
        "R113A | >40 TO <=100",
        "R114A | >100 TO <=1000",
        "R115A | >1000 TO <=10000",
        "R116A | >10000",
    ],
    [
        "R108A | <=1000",
        "R109A | >1000",
    ],
    [
        "R109A | >1000",
    ],
]

# Salmonella

ZOONOSIS_PARAM_VALUE_SALMONELLA_NO_POSITIVE = "RF-00000304-MCG | Salmonella"

MATRIX_VALUES_SALMONELLA_CARCASES = [
    "A004161A | food | Meat from pig - carcase",
    "A022801A | food | Meat from bovine animals - carcase",
    "A028081A | food | Meat from sheep - carcase",
    "A004941A | food | Meat from goat - carcase",
    "A005041A | food | Meat from horse - carcase",
    "A021141A | food | Meat from broilers (Gallus gallus) - carcase - chilled",
    "A033721A | food | Meat from turkey - carcase - chilled",
]

MATRIX_TERMS_SALMONELLA_CARCASES = [
    "Meat from pig - carcase",
    "Meat from bovine animals - carcase",
    "Meat from sheep - carcase",
    "Meat from goat - carcase",
    "Meat from horse - carcase",
    "Meat from broilers (Gallus gallus) - carcase - chilled",
    "Meat from turkey - carcase - chilled",
]

MATRIX_VALUES_SALMONELLA_FOODS = [
    "Aioli or garlic sauce",
    "Bakery products - cakes",
    "Bakery products - cakes - containing heat-treated cream",
    "Bakery products - desserts",
    "Bakery products - pastry",
    "Bakery products - pastry - biscuits",
    "Cheeses made from cows' milk - fresh - made from raw or low heat-treated milk",
    "Cheeses made from sheep's milk - fresh - made from raw or low heat-treated milk",
    "Cheeses, made from mixed milk from cows, sheep and/or goats - fresh - made from raw or low heat-treated milk",
    "Dairy products (excluding cheeses) - dairy desserts - chilled",
    "Dairy products (excluding cheeses) - ice-cream - made from pasteurised milk",
    "Eggs - table eggs",
    "Fruits - pre-cut - chilled",
    "Fruits and vegetables - pre-cut - ready-to-eat",
    "Meat from bovine animals - fresh - chilled",
    "Meat from bovine animals - minced meat - intended to be eaten cooked - chilled",
    "Meat from broilers (Gallus gallus) - fresh - chilled - conventional production",
    "Meat from broilers (Gallus gallus) - fresh - frozen",
    "Meat from broilers (Gallus gallus) - meat preparation - intended to be eaten cooked - chilled",
    "Meat from pig - meat preparation - intended to be eaten cooked - chilled",
    "Meat from pig - meat products - cooked, ready-to-eat",
    "Meat from pig - meat products - cooked, ready-to-eat - chilled",
    "Meat from pig - meat products - fermented sausages",
    "Meat, red meat (meat from bovines, pigs, goats, sheep, horses, donkeys, bison and water buffalos) - meat preparation - intended to be eaten cooked - chilled",
    "Other processed food products and prepared dishes - egg based dishes",
    "Other processed food products and prepared dishes - fish and seafood based dishes",
    "Other processed food products and prepared dishes - legumes based dishes",
    "Other processed food products and prepared dishes - meat based dishes",
    "Other processed food products and prepared dishes - pasta based dishes",
    "Other processed food products and prepared dishes - rice based dishes",
    "Other processed food products and prepared dishes - sandwiches - non-meat",
    "Other processed food products and prepared dishes - Sandwiches - with fish",
    "Other processed food products and prepared dishes - sandwiches - with meat",
    "Other processed food products and prepared dishes - sushi",
    "Other processed food products and prepared dishes - vegetable based dishes",
    "Ready-to-eat salads",
    "Ready-to-eat salads - containing mayonnaise",
]

MATRIX_TERMS_SALMONELLA_FOODS = MATRIX_VALUES_SALMONELLA_FOODS

MATRIX_TERMS_SALMONELLA_FOODS_SAMPWEIGHT_25 = [
    "Meat from broilers (Gallus gallus) - meat preparation - intended to be eaten cooked",
    "Meat from turkey - meat preparation - intended to be eaten cooked",
    "poultry meat - intended to be eaten cooked",
    "quails",
    "meat products - cooked, ready-to-eat",
    "meat products - fermented sausages",
    "meat products - intended to be eaten raw",
]

MATRIX_TERMS_SALMONELLA_FOODS_SAMPWEIGHT_10 = [
    "Meat from bovine animals - minced meat - intended to be eaten cooked",
    "Meat from pig - meat preparation - intended to be eaten cooked",
    "Meat, red meat (meat from bovines, pigs, goats, sheep, horses, donkeys, bison and water buffalos) - meat preparation - intended to be eaten cooked",
    "Mechanically separated meat",
]

SAMP_STAGE_VALUES_SALMONELLA_CARCASES = [
    "E311A | Slaughterhouse",
]

SAMP_STAGE_VALUES_SALMONELLA_FOODS = [
    "E510A | Wholesale",
    "E520A | Retail",
    "E700A | Storage",
    "E710A | Cold storage",
    "E009A | Final product at manufacturing level",
    "E940A | Canteen or workplace catering",
    "E900A | Catering",
    "E210A | Hospital or medical care facility",
    "E920A | Mobile retailer or market/street vendor",
    "E910A | Restaurant or Cafe or Pub or Bar or Hotel or Catering service",
    "E240A | School or kindergarten",
    "E930A | Take-away or fast-food outlet",
    "E950A | Temporary mass catering (fairs or festivals)",
    "E982A | Automatic distribution system for raw milk",
]

SAMP_TYPE_VALUES_SALMONELLA_FOODS = [
    "S019A | food sample",
]

SAMP_TYPE_VALUE_SALMONELLA_CARCASES_SWABS = "S021A | food sample - carcase swabs"
SAMP_TYPE_VALUE_SALMONELLA_CARCASES_NECK_SKIN = "S024A | food sample - neck skin"

SAMP_TYPE_VALUES_SALMONELLA_CARCASES = [
    SAMP_TYPE_VALUE_SALMONELLA_CARCASES_SWABS,
    SAMP_TYPE_VALUE_SALMONELLA_CARCASES_NECK_SKIN,
]

SAMP_CONTEXT_VALUES_SALMONELLA_CARCASES = [
    "K034A | Surveillance - based on Regulation 2073",
]

SAMPLER_VALUES_SALMONELLA_CARCASES = [
    "CX07A | Official, based on Regulation 2019/627",
    "CX01A | Industry sampling",
]

SAMPLER_VALUES_SALMONELLA_FOODS = [
    "CX02A | Official sampling",
    "CX01A | Industry sampling",
]

PROG_SAMP_STRATEGY_VALUES_SALMONELLA_CARCASES = [
    "ST10A | Objective sampling",
]

SAMP_UNIT_VALUES_SALMONELLA_CARCASES = [
    "G203A | single (food/feed)",
]

SAMP_WEIGHT_UNIT_VALUE_SALMONELLA_CARCASES_GRAM = "G148A | Gram"
SAMP_WEIGHT_UNIT_VALUE_SALMONELLA_CARCASES_SQUARE_CM = "G090A | Square centimetre"
ANMETHCODE_PREFIXES_SALMONELLA_CARCASES = [
    "F783A",
    "F835A",
    "F828A",
]

MATRIX_TERMS_SALMONELLA_CARCASES_SAMPWEIGHT_400 = [
    "Meat from pig - carcase",
    "Meat from bovine animals - carcase",
    "Meat from sheep - carcase",
    "Meat from goat - carcase",
    "Meat from horse - carcase",
]

MATRIX_TERMS_SALMONELLA_CARCASES_SAMPWEIGHT_25 = [
    "Meat from broilers (Gallus gallus) - carcase - chilled",
    "Meat from turkey - carcase - chilled",
]


# Listeria

ZOONOSIS_PARAM_VALUES_LISTERIA = [
    "RF-00000251-MCG | Listeria monocytogenes"
]

MATRIX_VALUES_LISTERIA = [
    "Aioli or garlic sauce",
    "Bakery products",
    "Bakery products - bread",
    "Bakery products - cakes",
    "Bakery products - cakes - containing heat-treated cream",
    "Bakery products - cakes - containing raw cream",
    "Bakery products - desserts",
    "Bakery products - desserts - containing heat-treated cream",
    "Bakery products - desserts - containing raw cream",
    "Bakery products - desserts - containing raw eggs",
    "Bakery products - desserts - containing raw eggs and cream",
    "Bakery products - pastry",
    "Bakery products - pastry - biscuits",
    "Bakery products - pastry - choux pastry",
    "Bakery products - pastry - made with raw eggs",
    "Basil bush",
    "Beet",
    "Berries and small fruit",
    "Beverages, alcoholic",
    "Beverages, non-alcoholic - soft drinks",
    "Blueberries",
    "Carrot",
    "Cereals and meals - flakes",
    "Cheese sauce",
    "Cheeses made from cows' milk - curd",
    "Cheeses made from cows' milk - fresh",
    "Cheeses made from cows' milk - fresh - made from pasteurised milk",
    "Cheeses made from cows' milk - fresh - made from raw or low heat-treated milk",
    "Cheeses made from cows' milk - hard - made from pasteurised milk",
    "Cheeses made from cows' milk - hard - made from raw or low heat-treated milk",
    "Cheeses made from cows' milk - soft and semi-soft",
    "Cheeses made from cows' milk - soft and semi-soft - made from pasteurised milk",
    "Cheeses made from cows' milk - soft and semi-soft - made from raw or low heat-treated milk",
    "Cheeses made from cows' milk - unspecified",
    "Cheeses made from cows' milk - unspecified - made from pasteurised milk",
    "Cheeses made from cows' milk - unspecified - made from raw or low heat-treated milk",
    "Cheeses made from goats' milk",
    "Cheeses made from goats' milk - fresh",
    "Cheeses made from goats' milk - fresh - made from pasteurised milk",
    "Cheeses made from goats' milk - fresh - made from raw or low heat-treated milk",
    "Cheeses made from goats' milk - hard",
    "Cheeses made from goats' milk - hard - made from pasteurised milk",
    "Cheeses made from goats' milk - hard - made from raw or low heat-treated milk",
    "Cheeses made from goats' milk - soft and semi-soft",
    "Cheeses made from goats' milk - soft and semi-soft - made from pasteurised milk",
    "Cheeses made from goats' milk - soft and semi-soft - made from raw or low heat-treated milk",
    "Cheeses made from goats' milk - unspecified",
    "Cheeses made from goats' milk - unspecified - made from pasteurised milk",
    "Cheeses made from goats' milk - unspecified - made from raw or low heat-treated milk",
    "Cheeses made from sheep's milk",
    "Cheeses made from sheep's milk - fresh",
    "Cheeses made from sheep's milk - fresh - made from pasteurised milk",
    "Cheeses made from sheep's milk - fresh - made from raw or low heat-treated milk",
    "Cheeses made from sheep's milk - hard",
    "Cheeses made from sheep's milk - hard - made from pasteurised milk",
    "Cheeses made from sheep's milk - hard - made from raw or low heat-treated milk",
    "Cheeses made from sheep's milk - soft and semi-soft",
    "Cheeses made from sheep's milk - soft and semi-soft - made from pasteurised milk",
    "Cheeses made from sheep's milk - soft and semi-soft - made from raw or low heat-treated milk",
    "Cheeses made from sheep's milk - unspecified",
    "Cheeses made from sheep's milk - unspecified - made from pasteurised milk",
    "Cheeses made from sheep's milk - unspecified - made from raw or low heat-treated milk",
    "Cheeses, made from mixed milk from cows, sheep and/or goats",
    "Cheeses, made from mixed milk from cows, sheep and/or goats - fresh",
    "Cheeses, made from mixed milk from cows, sheep and/or goats - fresh - made from pasteurised milk",
    "Cheeses, made from mixed milk from cows, sheep and/or goats - fresh - made from raw or low heat-treated milk",
    "Cheeses, made from mixed milk from cows, sheep and/or goats - hard",
    "Cheeses, made from mixed milk from cows, sheep and/or goats - hard - made from pasteurised milk",
    "Cheeses, made from mixed milk from cows, sheep and/or goats - hard - made from raw or low heat-treated milk",
    "Cheeses, made from mixed milk from cows, sheep and/or goats - soft and semi-soft",
    "Cheeses, made from mixed milk from cows, sheep and/or goats - soft and semi-soft - made from pasteurised milk",
    "Cheeses, made from mixed milk from cows, sheep and/or goats - soft and semi-soft - made from raw or low heat-treated milk",
    "Cheeses, made from mixed milk from cows, sheep and/or goats - unspecified",
    "Cheeses, made from mixed milk from cows, sheep and/or goats - unspecified - made from pasteurised milk",
    "Cheeses, made from mixed milk from cows, sheep and/or goats - unspecified - made from raw or low heat-treated milk",
    "Cheeses, made from unspecified milk or other animal milk",
    "Cheeses, made from unspecified milk or other animal milk - curd",
    "Cheeses, made from unspecified milk or other animal milk - fresh",
    "Cheeses, made from unspecified milk or other animal milk - fresh - made from pasteurised milk",
    "Cheeses, made from unspecified milk or other animal milk - fresh - made from raw or low heat-treated milk",
    "Cheeses, made from unspecified milk or other animal milk - hard",
    "Cheeses, made from unspecified milk or other animal milk - hard - made from pasteurised milk",
    "Cheeses, made from unspecified milk or other animal milk - hard - made from raw or low heat-treated milk",
    "Cheeses, made from unspecified milk or other animal milk - soft and semi-soft",
    "Cheeses, made from unspecified milk or other animal milk - soft and semi-soft - made from pasteurised milk",
    "Cheeses, made from unspecified milk or other animal milk - soft and semi-soft - made from raw or low heat-treated milk",
    "Cheeses, made from unspecified milk or other animal milk - spreadable",
    "Cheeses, made from unspecified milk or other animal milk - unspecified",
    "Cheeses, made from unspecified milk or other animal milk - unspecified - made from pasteurised milk",
    "Cheeses, made from unspecified milk or other animal milk - unspecified - made from raw or low heat-treated milk",
    "Cilantro",
    "Cinnamon",
    "Cocoa and cocoa preparations, coffee and tea",
    "Coconut",
    "Coconut - coconut products",
    "Confectionery products and pastes",
    "Confectionery products and pastes - chocolate-based product",
    "Confectionery products and pastes - hard candy",
    "Confectionery products and pastes - soft candy",
    "Cooked cured (or seasoned) bovine meat",
    "Corn salad",
    "Crustaceans - lobsters - cooked - frozen",
    "Crustaceans - prawns - cooked",
    "Crustaceans - prawns - cooked - chilled",
    "Crustaceans - prawns - cooked - frozen",
    "Crustaceans - prawns - shelled, shucked and cooked - chilled",
    "Crustaceans - prawns - shelled, shucked and cooked - frozen",
    "Crustaceans - shrimps - cooked",
    "Crustaceans - shrimps - cooked - chilled",
    "Crustaceans - shrimps - cooked - frozen",
    "Crustaceans - shrimps - shelled, shucked and cooked",
    "Crustaceans - shrimps - shelled, shucked and cooked - chilled",
    "Crustaceans - shrimps - shelled, shucked and cooked - frozen",
    "Crustaceans - unspecified - cooked",
    "Crustaceans - unspecified - cooked - chilled",
    "Crustaceans - unspecified - cooked - frozen",
    "Crustaceans - unspecified - shelled, shucked and cooked - chilled",
    "Crustaceans - unspecified - shelled, shucked and cooked - frozen",
    "Cucurbits fruiting vegetables",
    "Cured seasoned pork meat",
    "Curry",
    "Dairy products (excluding cheeses)",
    "Dairy products (excluding cheeses) - butter",
    "Dairy products (excluding cheeses) - butter - made from pasteurised milk",
    "Dairy products (excluding cheeses) - butter - made from raw or low heat-treated milk",
    "Dairy products (excluding cheeses) - cheese analogue",
    "Dairy products (excluding cheeses) - cream",
    "Dairy products (excluding cheeses) - cream - made from raw or low heat-treated milk",
    "Dairy products (excluding cheeses) - dairy desserts",
    "Dairy products (excluding cheeses) - dairy desserts - chilled",
    "Dairy products (excluding cheeses) - dairy desserts - frozen",
    "Dairy products (excluding cheeses) - dairy products, not specified",
    "Dairy products (excluding cheeses) - dairy products, not specified - made from pasteurised milk",
    "Dairy products (excluding cheeses) - dairy products, not specified - ready-to-eat",
    "Dairy products (excluding cheeses) - dairy products, not specified - ready-to-eat - made from pasteurised milk",
    "Dairy products (excluding cheeses) - fermented dairy products",
    "Dairy products (excluding cheeses) - fermented dairy products - fermented milk",
    "Dairy products (excluding cheeses) - ice-cream",
    "Dairy products (excluding cheeses) - ice-cream - made from pasteurised milk",
    "Dairy products (excluding cheeses) - ice-cream - made from raw or low heat-treated milk",
    "Dairy products (excluding cheeses) - milk powder and whey powder",
    "Dairy products (excluding cheeses) - milk-based drinks",
    "Dairy products (excluding cheeses) - yoghurt",
    "Dairy products (excluding cheeses) - yoghurt - made from pasteurised milk",
    "Dairy products, unspecified",
    "Desert date",
    "Egg products",
    "Egg products - dried",
    "Egg products - frozen",
    "Egg products - liquid",
    "Egg products - liquid - white - pasteurised",
    "Egg products - liquid - whole - pasteurised",
    "Egg products - liquid - yolk - pasteurised",
    "Egg products - ready-to-eat",
    "Endive",
    "Endive, curled",
    "Fish - canned",
    "Fish - cooked",
    "Fish - cooked - chilled",
    "Fish - cooked - frozen",
    "Fish - Fishery products from fish species associated with a high amount of histidine - not enzyme maturated - canned",
    "Fish - Fishery products from fish species associated with a high amount of histidine - which have undergone enzyme maturation treatment in brine",
    "Fish - Fishery products from fish species associated with a high amount of histidine - which have undergone enzyme maturation treatment in brine - canned",
    "Fish - gravad /slightly salted",
    "Fish - marinated",
    "Fish - sauce produced by fermentation of fishery products",
    "Fish - smoked",
    "Fish - smoked - cold-smoked",
    "Fish - smoked - hot-smoked",
    "Fishery products, unspecified - cooked",
    "Fishery products, unspecified - cooked - chilled",
    "Fishery products, unspecified - cooked - frozen",
    "Fishery products, unspecified - ready-to-eat",
    "Fishery products, unspecified - ready-to-eat - chilled",
    "Fishery products, unspecified - ready-to-eat - frozen",
    "Fishery products, unspecified - seafood pâté",
    "Fishery products, unspecified - smoked",
    "Follow-on formulae",
    "Food supplements and similar preparations",
    "Foodstuffs intended for special nutritional uses",
    "Foodstuffs intended for special nutritional uses - dietary foods for special medical purposes",
    "Foodstuffs intended for special nutritional uses - dried dietary foods for special medical purposes intended for infants below 6 months",
    "Foodstuffs intended for special nutritional uses - other food for infants and children",
    "Foodstuffs intended for special nutritional uses - processed cereal-based food for infants and young children",
    "Foodstuffs intended for special nutritional uses - ready-to-eat",
    "Foodstuffs intended for special nutritional uses - ready-to-eat meal for infants and young children",
    "Fruits - edible part",
    "Fruits - non-pre-cut",
    "Fruits - non-pre-cut - chilled",
    "Fruits - non-pre-cut - frozen",
    "Fruits - pre-cut",
    "Fruits - pre-cut - chilled",
    "Fruits - pre-cut - frozen",
    "Fruits - pre-cut - ready-to-eat",
    "Fruits - products",
    "Fruits - products - canned",
    "Fruits - products - dried",
    "Fruits - products - fruit purée",
    "Fruits - whole",
    "Fruits and vegetables",
    "Fruits and vegetables - non-pre-cut",
    "Fruits and vegetables - pre-cut",
    "Fruits and vegetables - pre-cut - ready-to-eat",
    "Fruits and vegetables - products",
    "Fruits, vegetables and juices (fresh)",
    "Garlic",
    "Garlic, common",
    "Herbs, vegetables and oil sauces",
    "Infant formula",
    "Infant formula - dried",
    "Infant formula - dried - intended for infants below 6 months",
    "Infant formula - liquid",
    "Infant formula - liquid - intended for infants below 6 months",
    "Infant formula - ready-to-eat",
    "Jelly palm",
    "Juice - fruit juice",
    "Juice - fruit juice - pasteurised",
    "Juice - fruit juice - unpasteurised",
    "Juice - mixed juice",
    "Juice - mixed juice - pasteurised",
    "Juice - mixed juice - unpasteurised",
    "Juice - vegetable juice",
    "Juice - vegetable juice - pasteurised",
    "Juice - vegetable juice - unpasteurised",
    "Lettuce",
    "Lettuce, head",
    "Lettuce, leaf",
    "Lupini bean",
    "Maize",
    "Mayonnaise sauce",
    "Meat from bovine animals - meat preparation - intended to be eaten raw",
    "Meat from bovine animals - meat preparation - intended to be eaten raw - chilled",
    "Meat from bovine animals - meat products - cooked, ready-to-eat",
    "Meat from bovine animals - meat products - cooked, ready-to-eat - chilled",
    "Meat from bovine animals - meat products - fermented sausages",
    "Meat from bovine animals - meat products - meat specialities",
    "Meat from bovine animals - meat products - pâté",
    "Meat from bovine animals - meat products - raw and intended to be eaten raw",
    "Meat from bovine animals - meat products - raw and intended to be eaten raw - chilled",
    "Meat from bovine animals - meat products - raw and intended to be eaten raw - frozen",
    "Meat from bovine animals - meat products - ready-to-eat",
    "Meat from bovine animals - meat products - unspecified, ready-to-eat",
    "Meat from bovine animals - minced meat - intended to be eaten raw - chilled",
    "Meat from bovine animals and pig - meat preparation - intended to be eaten raw",
    "Meat from bovine animals and pig - meat products",
    "Meat from bovine animals and pig - meat products - ready-to-eat",
    "Meat from broilers (Gallus gallus) - meat preparation - intended to be eaten raw",
    "Meat from broilers (Gallus gallus) - meat preparation - intended to be eaten raw - chilled",
    "Meat from broilers (Gallus gallus) - meat products - cooked, ready-to-eat",
    "Meat from broilers (Gallus gallus) - meat products - cooked, ready-to-eat - chilled",
    "Meat from broilers (Gallus gallus) - meat products - preserved",
    "Meat from broilers (Gallus gallus) - meat products - raw and intended to be eaten raw",
    "Meat from broilers (Gallus gallus) - meat products - raw and intended to be eaten raw - frozen",
    "Meat from broilers (Gallus gallus) - meat products - ready-to-eat",
    "Meat from deer (venison) - meat preparation - intended to be eaten raw - chilled",
    "Meat from deer (venison) - meat products - raw and intended to be eaten raw",
    "Meat from deer (venison) - meat products - raw and intended to be eaten raw - chilled",
    "Meat from deer (venison) - meat products - ready-to-eat",
    "Meat from duck - meat preparation - intended to be eaten raw",
    "Meat from duck - meat preparation - intended to be eaten raw - chilled",
    "Meat from duck - meat products - cooked, ready-to-eat",
    "Meat from duck - meat products - cooked, ready-to-eat - chilled",
    "Meat from duck - meat products - pâté",
    "Meat from duck - meat products - ready-to-eat",
    "Meat from farmed game - ratites - meat products - ready-to-eat",
    "Meat from horse - meat products - cooked, ready-to-eat",
    "Meat from horse - meat products - ready-to-eat",
    "Meat from other animal species or not specified - meat preparation - intended to be eaten raw",
    "Meat from other animal species or not specified - meat products",
    "Meat from other animal species or not specified - meat products - cooked, ready-to-eat",
    "Meat from other animal species or not specified - meat products - cooked, ready-to-eat - chilled",
    "Meat from other animal species or not specified - meat products - heat treated, ready to eat",
    "Meat from other animal species or not specified - meat products - pâté",
    "Meat from other animal species or not specified - meat products - raw and intended to be eaten raw",
    "Meat from other animal species or not specified - meat products - ready-to-eat",
    "Meat from other poultry species - meat preparation - intended to be eaten raw - chilled",
    "Meat from other poultry species - meat products",
    "Meat from other poultry species - meat products - cooked, ready-to-eat",
    "Meat from other poultry species - meat products - cooked, ready-to-eat - chilled",
    "Meat from pig - meat preparation - intended to be eaten raw",
    "Meat from pig - meat preparation - intended to be eaten raw - chilled",
    "Meat from pig - meat products",
    "Meat from pig - meat products - cooked ham",
    "Meat from pig - meat products - cooked ham - non-sliced",
    "Meat from pig - meat products - cooked ham - sliced",
    "Meat from pig - meat products - cooked, ready-to-eat",
    "Meat from pig - meat products - cooked, ready-to-eat - chilled",
    "Meat from pig - meat products - fermented sausages",
    "Meat from pig - meat products - meat specialities",
    "A017281A | food | Meat from pig - meat products - pâté",
    "Meat from pig - meat products - raw and intended to be eaten raw",
    "Meat from pig - meat products - raw and intended to be eaten raw - chilled",
    "Meat from pig - meat products - raw ham",
    "Meat from pig - meat products - ready-to-eat",
    "Meat from pig - meat products - unspecified, ready-to-eat",
    "Meat from poultry, unspecified - meat preparation - intended to be eaten raw",
    "Meat from poultry, unspecified - meat products - cooked, ready-to-eat",
    "Meat from poultry, unspecified - meat products - cooked, ready-to-eat - chilled",
    "Meat from poultry, unspecified - meat products - raw and intended to be eaten raw",
    "Meat from poultry, unspecified - meat products - ready-to-eat",
    "Meat from quails - meat products - preserved",
    "Meat from rabbit - meat products - pâté",
    "Meat from rabbit - meat products - ready-to-eat",
    "Meat from turkey - meat preparation - intended to be eaten raw - chilled",
    "Meat from turkey - meat products",
    "Meat from turkey - meat products - cooked, ready-to-eat",
    "Meat from turkey - meat products - cooked, ready-to-eat - chilled",
    "Meat from turkey - meat products - raw and intended to be eaten raw",
    "Meat from turkey - meat products - raw and intended to be eaten raw - chilled",
    "Meat from turkey - meat products - raw but intended to be eaten cooked - chilled",
    "Meat from turkey - meat products - ready-to-eat",
    "Meat from wild boar - meat preparation - intended to be eaten raw",
    "Meat from wild boar - meat products - cooked, ready-to-eat - chilled",
    "Meat from wild boar - meat products - pâté",
    "Meat from wild boar - meat products - raw and intended to be eaten raw",
    "Meat from wild boar - meat products - ready-to-eat",
    "Meat from wild game - birds - meat products - cooked, ready-to-eat",
    "Meat from wild game - birds - meat products - raw but intended to be eaten cooked - chilled",
    "Meat from wild game - birds - meat products - ready-to-eat",
    "Meat from wild game - land mammals - meat products - raw and intended to be eaten raw",
    "Meat sauce",
    "Meat, mixed meat - meat preparation - intended to be eaten raw",
    "Meat, mixed meat - meat preparation - intended to be eaten raw - chilled",
    "Meat, mixed meat - meat products - cooked, ready-to-eat",
    "Meat, mixed meat - meat products - cooked, ready-to-eat - chilled",
    "Meat, mixed meat - meat products - cooked, ready-to-eat - sliced",
    "Meat, mixed meat - meat products - pâté",
    "Meat, mixed meat - meat products - raw and intended to be eaten raw",
    "Meat, mixed meat - meat products - ready-to-eat",
    "Meat, mixed meat - minced meat - intended to be eaten raw",
    "Melons (except watermelon)",
    "Milk from other animal species or unspecified - pasteurised milk",
    "Milk, cows' - pasteurised milk",
    "Milk, cows' - UHT milk",
    "Milk, goats' - pasteurised milk",
    "Milk, sheep's - pasteurised milk",
    "Milk, sheep's - pasteurised milk - low pasteurisation",
    "Molluscan shellfish - cooked",
    "Molluscan shellfish - cooked - chilled",
    "Molluscan shellfish - cooked - frozen",
    "Molluscan shellfish - shelled, shucked and cooked",
    "Molluscan shellfish - shelled, shucked and cooked - chilled",
    "Molluscan shellfish - shelled, shucked and cooked - frozen",
    "Mung bean sprouts",
    "Mushrooms",
    "Mushrooms cooked sauce",
    "Nut/seeds paste/emulsion/mass - Peanut butter",
    "Nuts and nut products",
    "Nuts and nut products - roasted",
    "Oats drink",
    "Other processed food products and prepared dishes",
    "Other processed food products and prepared dishes - cereal bars",
    "Other processed food products and prepared dishes - chips, crisps, fries and dough-based analogues",
    "Other processed food products and prepared dishes - egg based dishes",
    "Other processed food products and prepared dishes - finger food",
    "Other processed food products and prepared dishes - fish and seafood based dishes",
    "Other processed food products and prepared dishes - ices and similar frozen desserts",
    "Other processed food products and prepared dishes - ices and similar frozen desserts - water-based ice creams",
    "Other processed food products and prepared dishes - legumes based dishes",
    "Other processed food products and prepared dishes - meat based dishes",
    "Other processed food products and prepared dishes - mushroom based dishes",
    "Other processed food products and prepared dishes - noodles",
    "Other processed food products and prepared dishes - pasta",
    "Other processed food products and prepared dishes - pasta - filled pasta",
    "Other processed food products and prepared dishes - pasta - simple pasta",
    "Other processed food products and prepared dishes - pasta based dishes",
    "Other processed food products and prepared dishes - pasta/rice salad",
    "Other processed food products and prepared dishes - pizza and pizza-like dishes",
    "Other processed food products and prepared dishes - porridge",
    "Other processed food products and prepared dishes - potato based dishes",
    "Other processed food products and prepared dishes - rice based dishes",
    "Other processed food products and prepared dishes - sandwiches",
    "Other processed food products and prepared dishes - sandwiches - non-meat",
    "Other processed food products and prepared dishes - Sandwiches - with fish",
    "Other processed food products and prepared dishes - sandwiches - with meat",
    "Other processed food products and prepared dishes - snacks other than chips and similar",
    "Other processed food products and prepared dishes - sushi",
    "Other processed food products and prepared dishes - unspecified",
    "Other processed food products and prepared dishes - unspecified - containing raw egg",
    "Other processed food products and prepared dishes - unspecified - containing raw egg - chilled",
    "Other processed food products and prepared dishes - unspecified - ready-to-eat foods",
    "Other processed food products and prepared dishes - unspecified - ready-to-eat foods - chilled",
    "Other processed food products and prepared dishes - unspecified - ready-to-eat foods - frozen",
    "Other processed food products and prepared dishes - vegetable based dishes",
    "Other processed food products and prepared dishes - vegetarian pâté",
    "Papaya",
    "Peppers",
    "Potato chips",
    "Pumpkins",
    "Radish",
    "Raspberries, red",
    "Ready-to-eat salads",
    "Ready-to-eat salads - containing mayonnaise",
    "Red pitaya",
    "Roe",
    "Roe - chilled",
    "Sauce and dressings",
    "Sauce and dressings - mayonnaise",
    "Seeds, dried",
    "Seeds, dried - flour/meal or finely ground powder",
    "Seeds, dried - intended for sprouting",
    "Seeds, sprouted",
    "Seeds, sprouted - ready-to-eat",
    "Seeds, sprouted - shoot",
    "Snails - cooked",
    "Solanacea fruiting vegetables",
    "Soups - ready-to-eat",
    "Soya drink",
    "Soyabeans sprouts",
    "Spice seeds",
    "Spices and herbs",
    "Spices and herbs - dried",
    "Spices and herbs - dried - irradiated",
    "Spices and herbs - dried - non-irradiated",
    "Spices and herbs - fresh",
    "Spinach",
    "Spring onion",
    "Strawberries",
    "Sunflower shoots and sprouts",
    "Surimi",
    "Surimi - chilled",
    "Sweet corn",
    "Tamarind",
    "Tomato ketchup and related sauces",
    "Vegetables",
    "Vegetables - bean",
    "Vegetables - brassica",
    "Vegetables - bulb/ clove",
    "Vegetables - leaves",
    "Vegetables - non-pre-cut",
    "Vegetables - non-pre-cut - frozen",
    "Vegetables - pre-cut",
    "Vegetables - pre-cut - frozen vegetables",
    "Vegetables - pre-cut - ready-to-eat",
    "Vegetables - products",
    "Vegetables - products - canned",
    "Vegetables - products - cooked",
    "Vegetables - products - cooked - chilled",
    "Vegetables - products - cooked - frozen",
    "Vegetables - products - cream",
    "Vegetables - products - dried",
    "Vegetables - products - fruit purée",
    "Vegetables - roots and tubers",
    "Vegetables - stem and stalks",
    "Vegetables-based cooked sauce",
    "Water - bottled water",
    "Water - potable water",
    "Watermelon",
]

SAMP_STAGE_LISTERIA = [ 
    "E510A | Wholesale",
    "E520A | Retail",
    "E700A | Storage",
    "E710A | Cold storage",
    "E009A | Final product at manufacturing level",
    "E940A |Canteen o workplace catering",
    "E900A |Catering",
    "E210A |Hospital or medical care facility",
    "E920A |Mobile retailer or market/street vendor",
    "E910A |Restaurant or Cafe or Pub or Bar or Hotel or Catering service",
    "E240A |School or kindergarten",
    "E930A |Take-away or fast-food outlet",
    "E950A |Temporary mass catering (fairs or festivals)" ]


SAMP_TYPE_VALUES_LISTERIA = ["S019A | Food sample"]

SAMP_CONTEXT_VALUES_LISTERIA = [
    "K034A | Surveillance - based on Regulation 2073",
    "K026A | Surveillance",
]

SAMPLER_VALUES_LISTERIA = [
    "CX02A | Official sampling",
    "CX01A | Industry sampling"]

PROG_SAMP_STRATEGY_VALUES_LISTERIA = ["ST10A | Objective sampling"]

SAMP_UNIT_VALUES_LISTERIA = ["G203A | Single (food/feed)"]

SAMP_WEIGHT_VALUES_LISTERIA = [10, 25]

SAMP_WEIGHT_UNIT_VALUES_LISTERIA = ["G148A | Gram"]

# Valores de anMethCode separados por tipo de metodo para las reglas dependientes.
ANMETHCODE_DETECTION_VALUES_LISTERIA = [
    "F610A | ISO 11290-1:2017 Listeria",
    "F830A | Alternative method authorized by competent authorities validated according to EN ISO 16140-2 in comparison with EN/ISO 11290-1:2017 Listeria, and certified if proprietary method.",
    "F828A | Alternative detection analytical method authorized by competent authorities validated in accordance with other internationally accepted scientific protocols, and certified if proprietary method.",
]

ANMETHCODE_ENUMERATION_VALUES_LISTERIA = [
    "F611A | ISO 11290-2:2017 Listeria",
    "F831A | Alternative method authorized by competent authorities validated according to EN ISO 16140-2 in comparison with EN/ISO 11290-2:2017 Listeria and certified for proprietary method.",
    "F829A | Alternative enumeration analytical method authorized by competent authorities validated in accordance with other internationally accepted scientific protocols, and certified if proprietary method.",
]

ANMETHCODE_VALUES_LISTERIA = (
    ANMETHCODE_DETECTION_VALUES_LISTERIA
    + ANMETHCODE_ENUMERATION_VALUES_LISTERIA
)

QUANTITY_VALUES_LISTERIA = ["R073A | <=100", "R077A | >100"]

# E. coli (STEC)

ZOONOSIS_PARAM_VALUE_STEC_NO_POSITIVE = (
    "RF-00000132-MCG | Shiga toxin-producing Escherichia coli (STEC)"
)

MATRIX_TERMS_STEC = [
    "seeds, sprouted",
    "seeds, sprouted-ready-to-eat",
    "seeds, sprouted - non-ready-to-eat",
    "seeds, sprouted - shoot",
]

SAMP_STAGE_VALUES_STEC = [
    "E510A | Wholesale",
    "E520A | Retail",
    "E700A | Storage",
    "E710A | Cold storage",
    "E009A | Final product at manufacturing level",
    "E940A | Canteen o workplace catering",
    "E900A |Catering",
    "E210A |Hospital or medical care facility",
    "E920A |Mobile retailer or market/street vendor",
    "E910A |Restaurant or Cafe or Pub or Bar or Hotel or Catering service",
    "E240A |School or kindergarten",
    "E930A |Take-away or fast-food outlet",
    "E950A |Temporary mass catering (fairs or festivals)",
]

SAMP_TYPE_VALUES_STEC = [
    "S019A | food sample",
]

SAMP_CONTEXT_VALUES_STEC = [
    "K034A | Surveillance - based on Regulation 2073",
]

SAMPLER_VALUES_STEC = [
    "CX02A | Official sampling",
    "CX01A | Industry sampling",
]

PROG_SAMP_STRATEGY_VALUES_STEC = [
    "ST10A | Objective sampling",
]

SAMP_UNIT_VALUES_STEC = [
    "G203A | single (food/feed)",
]

SAMP_WEIGHT_VALUES_STEC = [
    "25",
]

SAMP_WEIGHT_UNIT_VALUES_STEC = [
    "G148A | Gram",
]

ANMETHCODE_PREFIXES_STEC = [
    "F173A",
    "F841A",
    "F828A",
]
