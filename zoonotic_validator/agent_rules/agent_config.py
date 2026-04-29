# agent_rules/agent_config.py
# ConfiguraciÃ³n centralizada de reglas de validaciÃ³n especÃ­ficas para cada agente zoonÃ³tico.
# 
# Estructura de cada agente:
# {
#     "agent_code": "Tri",  # CÃ³digo del agente (debe coincidir con valid_agent_codes en config.py)
#     "agent_name": "Trichinella",
#     "specific_rules": {
#         "column_name": {
#             "allowed_values": ["valor1", "valor2"],  # Si estÃ¡ vacÃ­o [], cualquier valor es vÃ¡lido
#             "required": True/False,
#             "error_code": "E0XX",  # CÃ³digo de error especÃ­fico para este agente
#             "error_message": "Mensaje de error personalizado"
#         }
#     }
# }

from typing import Dict, List, Any

from . import agent_values

AGENT_SPECIFIC_RULES: Dict[str, Dict[str, Any]] = {
    # ========================================================================
    # TRICHINELLA
    # ========================================================================
    "Tri": {
        "agent_name": "Trichinella",
        "columns": {
        }
    },
    
    # ========================================================================
    # SALMONELLA
    # ========================================================================
    "Sal": {
        "agent_name": "Salmonella",
        "validate_matrix_via_groups": True,
        "matrix_groups_error_message": "El campo 'matrix' para Salmonella debe corresponder claramente a una matrix valida de canales o a una matrix valida de alimentos.",
        "columns": {
            "sampContext": {
                "allowed_values": agent_values.SAMP_CONTEXT_VALUES_SALMONELLA_CARCASES,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampContext' para Salmonella debe ser exactamente: 'K034A | Surveillance - based on Regulation 2073'",
            },
            "progSampStrategy": {
                "allowed_values": agent_values.PROG_SAMP_STRATEGY_VALUES_SALMONELLA_CARCASES,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'progSampStrategy' para Salmonella debe ser exactamente: 'ST10A | Objective sampling'",
            },
            "sampUnit": {
                "allowed_values": agent_values.SAMP_UNIT_VALUES_SALMONELLA_CARCASES,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampUnit' para Salmonella debe ser exactamente: 'G203A | single (food/feed)'",
            },
            "anMethCode": {
                "allowed_values": agent_values.ANMETHCODE_PREFIXES_SALMONELLA_CARCASES,
                "matched_type": "starts_with",
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'anMethCode' para Salmonella debe empezar por uno de estos codigos: 'F783A', 'F835A' o 'F828A'.",
            },
        },
        "zoonosis_param_dependent_rules": {
            "totUnitsPositive": {
                "zero_values": [
                    agent_values.ZOONOSIS_PARAM_VALUE_SALMONELLA_NO_POSITIVE,
                ],
                "positive_for_other_values": True,
            },
        },
        "matrix_groups": {
            "carcases": {
                "label": "canales",
                "matched_type": "contains",
                "matrix_values": agent_values.MATRIX_TERMS_SALMONELLA_CARCASES,
                "matrix_dependent_rules": {
                    "sampWeight": [
                        {
                            "matrix_values": agent_values.MATRIX_TERMS_SALMONELLA_CARCASES_SAMPWEIGHT_400,
                            "matched_type": "contains",
                            "expected_value": 400,
                            "required": True,
                            "label": "pig, bovine, sheep, goat o horse carcase",
                        },
                        {
                            "matrix_values": agent_values.MATRIX_TERMS_SALMONELLA_CARCASES_SAMPWEIGHT_25,
                            "matched_type": "contains",
                            "expected_value": 25,
                            "required": True,
                            "label": "broilers o turkey carcase",
                        },
                    ],
                    "sampType": [
                        {
                            "matrix_values": agent_values.MATRIX_TERMS_SALMONELLA_CARCASES_SAMPWEIGHT_400,
                            "matched_type": "contains",
                            "expected_value": agent_values.SAMP_TYPE_VALUE_SALMONELLA_CARCASES_SWABS,
                            "required": False,
                            "label": "pig, bovine, sheep, goat o horse carcase",
                        },
                        {
                            "matrix_values": agent_values.MATRIX_TERMS_SALMONELLA_CARCASES_SAMPWEIGHT_25,
                            "matched_type": "contains",
                            "expected_value": agent_values.SAMP_TYPE_VALUE_SALMONELLA_CARCASES_NECK_SKIN,
                            "required": False,
                            "label": "broilers o turkey carcase",
                        },
                    ],
                    "sampWeightUnit": [
                        {
                            "matrix_values": agent_values.MATRIX_TERMS_SALMONELLA_CARCASES_SAMPWEIGHT_400,
                            "matched_type": "contains",
                            "expected_value": agent_values.SAMP_WEIGHT_UNIT_VALUE_SALMONELLA_CARCASES_SQUARE_CM,
                            "required": True,
                            "label": "pig, bovine, sheep, goat o horse carcase",
                        },
                        {
                            "matrix_values": agent_values.MATRIX_TERMS_SALMONELLA_CARCASES_SAMPWEIGHT_25,
                            "matched_type": "contains",
                            "expected_value": agent_values.SAMP_WEIGHT_UNIT_VALUE_SALMONELLA_CARCASES_GRAM,
                            "required": True,
                            "label": "broilers o turkey carcase",
                        },
                    ],
                },
                "columns": {
                    "sampStage": {
                        "allowed_values": agent_values.SAMP_STAGE_VALUES_SALMONELLA_CARCASES,
                        "required": True,
                        "error_code": "E002",
                        "error_message": "El campo 'sampStage' para Salmonella en canales debe ser exactamente: 'E311A | Slaughterhouse'",
                    },
                    "sampType": {
                        "allowed_values": [],
                        "required": False,
                        "error_code": "E002",
                        "error_message": "El campo 'sampType' para Salmonella en canales depende de la matrix.",
                    },
                    "sampler": {
                        "allowed_values": agent_values.SAMPLER_VALUES_SALMONELLA_CARCASES,
                        "required": True,
                        "error_code": "E002",
                        "error_message": "El campo 'sampler' para Salmonella en canales debe ser exactamente uno de: 'CX07A | Official, based on Regulation 2019/627' o 'CX01A | Industry sampling'",
                    },
                },
            },
            "foods": {
                "label": "alimentos",
                "matched_type": "contains",
                "matrix_values": agent_values.MATRIX_TERMS_SALMONELLA_FOODS,
                "matrix_dependent_rules": {
                    "sampWeight": [
                        {
                            "matrix_values": agent_values.MATRIX_TERMS_SALMONELLA_FOODS_SAMPWEIGHT_25,
                            "matched_type": "contains",
                            "expected_value": 25,
                            "required": True,
                            "label": "minced meat, meat products o meat preparation de broiler/turkey/poultry/quails",
                        },
                        {
                            "matrix_values": agent_values.MATRIX_TERMS_SALMONELLA_FOODS_SAMPWEIGHT_10,
                            "matched_type": "contains",
                            "expected_value": 10,
                            "required": True,
                            "label": "minced meat o meat preparation intended to be eaten cooked de otras especies, o mechanically separated meat",
                        },
                    ],
                },
                "columns": {
                    "sampStage": {
                        "allowed_values": agent_values.SAMP_STAGE_VALUES_SALMONELLA_FOODS,
                        "required": True,
                        "error_code": "E002",
                        "error_message": "El campo 'sampStage' para Salmonella en alimentos debe ser exactamente uno de los valores permitidos para alimentos.",
                    },
                    "sampType": {
                        "allowed_values": agent_values.SAMP_TYPE_VALUES_SALMONELLA_FOODS,
                        "required": False,
                        "error_code": "E002",
                        "error_message": "El campo 'sampType' para Salmonella en alimentos debe ser exactamente: 'S019A | food sample'.",
                    },
                    "sampler": {
                        "allowed_values": agent_values.SAMPLER_VALUES_SALMONELLA_FOODS,
                        "required": True,
                        "error_code": "E002",
                        "error_message": "El campo 'sampler' para Salmonella en alimentos debe ser exactamente uno de: 'CX02A | Official sampling' o 'CX01A | Industry sampling'.",
                    },
                    "sampWeightUnit": {
                        "allowed_values": [agent_values.SAMP_WEIGHT_UNIT_VALUE_SALMONELLA_CARCASES_GRAM],
                        "required": True,
                        "error_code": "E002",
                        "error_message": "El campo 'sampWeightUnit' para Salmonella en alimentos debe ser exactamente: 'G148A | Gram'.",
                    },
                },
            },
        },
    },
    
    # ========================================================================
    # CAMPYLOBACTER
    # ========================================================================
    "Camp": {
        "agent_name": "Campylobacter",
        "columns": {
            "matrix": {
                "allowed_values": agent_values.MATRIX_VALUES_CAMPYLOBACTER,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'matrix' para Campylobacter debe ser exactamente: 'A021141A | food | Meat from broilers (Gallus gallus) - carcase – chilled'",
            },
            "sampStage": {
                "allowed_values": agent_values.SAMP_STAGE_VALUES_CAMPYLOBACTER,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampStage' para Campylobacter debe ser exactamente: 'E311A | Slaughterhouse'",
            },
            "sampType": {
                "allowed_values": agent_values.SAMP_TYPE_VALUES_CAMPYLOBACTER,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampType' para Campylobacter debe ser exactamente: 'S024A | food sample - neck skin'",
            },
            "sampContext": {
                "allowed_values": agent_values.SAMP_CONTEXT_VALUES_CAMPYLOBACTER,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampContext' para Campylobacter debe ser exactamente: 'K034A | Surveillance – based on Regulation 2073'",
            },
            "sampler": {
                "allowed_values": agent_values.SAMPLER_VALUES_CAMPYLOBACTER,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampler' para Campylobacter debe ser exactamente uno de: 'CX07A | Official, based on Regulation 2019/627' o 'CX01A | Industry sampling'",
            },
            "progSampStrategy": {
                "allowed_values": agent_values.PROG_SAMP_STRATEGY_VALUES_CAMPYLOBACTER,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'progSampStrategy' para Campylobacter debe ser exactamente: 'ST10A | Objective sampling'",
            },
            "sampUnit": {
                "allowed_values": agent_values.SAMP_UNIT_VALUES_CAMPYLOBACTER,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampUnit' para Campylobacter debe ser exactamente: 'G203A | single (food/feed)'",
            },
            "sampWeight": {
                "allowed_values": agent_values.SAMP_WEIGHT_VALUES_CAMPYLOBACTER,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampWeight' para Campylobacter debe ser exactamente: 10",
            },
            "sampWeightUnit": {
                "allowed_values": agent_values.SAMP_WEIGHT_UNIT_VALUES_CAMPYLOBACTER,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampWeightUnit' para Campylobacter debe ser exactamente: 'G148A | Gram'",
            },
            "anMethCode": {
                "allowed_values": agent_values.ANMETHCODE_PREFIXES_CAMPYLOBACTER,
                "matched_type": "starts_with",
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'anMethCode' para Campylobacter debe empezar por uno de estos codigos: 'F616A | ISO 10272-2:2017 Campylobacter', 'F834A' o 'F829A'.",
            },
            "quantity": {
                "allowed_values": agent_values.QUANTITY_VALUES_CAMPYLOBACTER,
                "required": False,
                "error_code": "E002",
                "error_message": "El campo 'quantity' para Campylobacter debe ser uno de los valores permitidos para los grupos de recuento.",
            },
        },
        "zoonosis_param_dependent_rules": {
            "totUnitsPositive": {
                "zero_values": [
                    agent_values.ZOONOSIS_PARAM_VALUE_CAMPYLOBACTER_NO_POSITIVE,
                ],
                "positive_for_other_values": True,
            },
        },
        "quantity_group_rules": {
            "allowed_sequences": agent_values.QUANTITY_GROUP_SEQUENCES_CAMPYLOBACTER,
            "group_excluded_fields": ["recId", "quantity", "unitsPositive", "unitsTested"],
            "require_consecutive_rows": True,
            "error_message": (
                "Para Campylobacter, las filas relacionadas deben formar exactamente una de estas secuencias en 'quantity': "
                "'R111A | <=10' + 'R112A | >10 TO <=40' + 'R113A | >40 TO <=100' + "
                "'R114A | >100 TO <=1000' + 'R115A | >1000 TO <=10000' + 'R116A | >10000'; "
                "o 'R108A | <=1000' + 'R109A | >1000'; o una sola fila con 'R109A | >1000'."
            ),
        },
    },
    
    # ========================================================================
    # LISTERIA
    # ========================================================================
    "Lis": {
        "agent_name": "Listeria",
        "columns": {
            "zoonosis_param": {
                "allowed_values": agent_values.ZOONOSIS_PARAM_VALUES_LISTERIA,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'zoonosis_param' para Listeria debe ser exactamente: 'RF-00000251-MCG | Listeria monocytogenes'"
            },
            "matrix": {
                "matched_type": "contains",  # Para permitir que el valor contenga el código, no necesariamente sea exacto. Si no se define se asume exacto
                "allowed_values": agent_values.MATRIX_VALUES_LISTERIA,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'matrix' para Listeria debe ser uno de los valores permitidos"
            },
            "sampStage": {
                "allowed_values": [],  # Sin valores especÃ­ficos por ahora
                "required": True,
                "error_code": "E001",
                "error_message": "El campo 'sampStage' es obligatorio para Listeria y no puede estar vacÃ­o"
            },
            "sampType": {
                "allowed_values": agent_values.SAMP_TYPE_VALUES_LISTERIA,
                "required": False,
                "error_code": "E002",
                "error_message": "El campo 'sampType' para Listeria debe ser exactamente: 'S019A | Food sample'"
            },
            "sampContext": {
                "allowed_values": agent_values.SAMP_CONTEXT_VALUES_LISTERIA,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampContext' para Listeria debe ser exactamente uno de: 'K034A | Surveillance - based on Regulation 2073' o 'K026A | Surveillance'"
            },
            "sampler": {
                "allowed_values": agent_values.SAMPLER_VALUES_LISTERIA,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampler' para Listeria debe ser exactamente uno de: 'CX02A | Official sampling' o 'CX01A | Industry sampling'"
            },
            "progSampStrategy": {
                "allowed_values": agent_values.PROG_SAMP_STRATEGY_VALUES_LISTERIA,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'progSampStrategy' para Listeria debe ser exactamente: 'ST10A | Objective sampling'"
            },
            "sampUnit": {
                "allowed_values": agent_values.SAMP_UNIT_VALUES_LISTERIA,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampUnit' para Listeria debe ser exactamente: 'G203A | Single (food/feed)'"
            },
            "sampWeightUnit": {
                "allowed_values": agent_values.SAMP_WEIGHT_UNIT_VALUES_LISTERIA,
                "required": False,
                "error_code": "E002",
                "error_message": "El campo 'sampWeightUnit' para Listeria debe ser exactamente: 'G148A | Gram'"
            },
            "anMethCode": {
                "allowed_values": agent_values.ANMETHCODE_VALUES_LISTERIA,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'anMethCode' para Listeria debe ser exactamente uno de estos metodos: 'F610A | ISO 11290-1:2017 Listeria', 'F830A | Alternative method authorized by competent authorities validated according to EN ISO 16140-2 in comparison with EN/ISO 11290-1:2017 Listeria, and certified if proprietary method.', 'F828A | Alternative detection analytical method authorized by competent authorities validated in accordance with other internationally accepted scientific protocols, and certified if proprietary method.', 'F611A | ISO 11290-2:2017 Listeria', 'F831A | Alternative method authorized by competent authorities validated according to EN ISO 16140-2 in comparison with EN/ISO 11290-2:2017 Listeria and certified for proprietary method.', o 'F829A | Alternative enumeration analytical method authorized by competent authorities validated in accordance with other internationally accepted scientific protocols, and certified if proprietary method.'"
            },
            "totUnitsTested": {
                "allowed_values": [],  # Sin valores especÃ­ficos por ahora
                "required": True,
                "error_code": "E001",
                "error_message": "El campo 'totUnitsTested' es obligatorio para Listeria y no puede estar vacÃ­o"
            },
            "totUnitsPositive": {
                "allowed_values": [],  # Sin valores especÃ­ficos por ahora
                "required": True,
                "error_code": "E001",
                "error_message": "El campo 'totUnitsPositive' es obligatorio para Listeria y no puede estar vacÃ­o"
            }
        },
        "method_groups": {
            "detection": {
                "label": "deteccion",
                "anMethCode_values": agent_values.ANMETHCODE_DETECTION_VALUES_LISTERIA,
                "sampWeight": 25,
                "quantity_lines": [],
            },
            "enumeration": {
                "label": "recuento",
                "anMethCode_values": agent_values.ANMETHCODE_ENUMERATION_VALUES_LISTERIA,
                "sampWeight": 10,
                "quantity_lines": agent_values.QUANTITY_VALUES_LISTERIA,
            },
        },
    },
    
    # ========================================================================
    # YERSINIA
    # ========================================================================
    "Yer": {
        "agent_name": "Yersinia",
        "columns": {
        }
    },
    
    # ========================================================================
    # E. COLI (STEC)
    # ========================================================================
    "Ecoli": {
        "agent_name": "E. coli (STEC)",
        "columns": {
            "matrix": {
                "matched_type": "contains",
                "allowed_values": agent_values.MATRIX_TERMS_STEC,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'matrix' para STEC debe contener alguno de estos valores: seeds, sprouted; seeds, sprouted-ready-to-eat; seeds, sprouted - non-ready-to-eat; seeds, sprouted - shoot.",
            },
            "sampStage": {
                "allowed_values": agent_values.SAMP_STAGE_VALUES_STEC,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampStage' para STEC debe ser uno de los valores permitidos para STEC.",
            },
            "sampType": {
                "allowed_values": agent_values.SAMP_TYPE_VALUES_STEC,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampType' para STEC debe ser exactamente: 'S019A | food sample'.",
            },
            "sampContext": {
                "allowed_values": agent_values.SAMP_CONTEXT_VALUES_STEC,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampContext' para STEC debe ser exactamente: 'K034A | Surveillance - based on Regulation 2073'.",
            },
            "sampler": {
                "allowed_values": agent_values.SAMPLER_VALUES_STEC,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampler' para STEC debe ser exactamente uno de: 'CX02A | Official sampling' o 'CX01A | Industry sampling'.",
            },
            "progSampStrategy": {
                "allowed_values": agent_values.PROG_SAMP_STRATEGY_VALUES_STEC,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'progSampStrategy' para STEC debe ser exactamente: 'ST10A | Objective sampling'.",
            },
            "sampUnit": {
                "allowed_values": agent_values.SAMP_UNIT_VALUES_STEC,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampUnit' para STEC debe ser exactamente: 'G203A | single (food/feed)'.",
            },
            "sampWeight": {
                "allowed_values": agent_values.SAMP_WEIGHT_VALUES_STEC,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampWeight' para STEC debe ser exactamente: 25.",
            },
            "sampWeightUnit": {
                "allowed_values": agent_values.SAMP_WEIGHT_UNIT_VALUES_STEC,
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'sampWeightUnit' para STEC debe ser exactamente: 'G148A | Gram'.",
            },
            "anMethCode": {
                "allowed_values": agent_values.ANMETHCODE_PREFIXES_STEC,
                "matched_type": "starts_with",
                "required": True,
                "error_code": "E002",
                "error_message": "El campo 'anMethCode' para STEC debe empezar por uno de estos codigos: 'F173A', 'F841A' o 'F828A'.",
            },
        },
        "zoonosis_param_dependent_rules": {
            "totUnitsPositive": {
                "zero_values": [
                    agent_values.ZOONOSIS_PARAM_VALUE_STEC_NO_POSITIVE,
                ],
                "positive_for_other_values": True,
            },
        },
    },
    
    # ========================================================================
    # MYCOBACTERIUM (Tuberculosis)
    # ========================================================================
    "Myc": {
        "agent_name": "Mycobacterium (Tuberculosis)",
        "columns": {
        }
    },
    
    # ========================================================================
    # CRONOBACTER
    # ========================================================================
    "Cro": {
        "agent_name": "Cronobacter",
        "columns": {
        }
    },
    
    # ========================================================================
    # ECHINOCOCCUS
    # ========================================================================
    "Ech": {
        "agent_name": "Echinococcus",
        "columns": {
        }
    },
    
    # ========================================================================
    # CYSTICERCUS
    # ========================================================================
    "Cys": {
        "agent_name": "Cysticercus",
        "columns": {
        }
    },
    
    # ========================================================================
    # ENTEROTOXINAS ESTAFILOCOCCIAS
    # ========================================================================
    "ToxSa": {
        "agent_name": "Enterotoxinas Estafilococcias",
        "columns": {
        }
    },
    
    # ========================================================================
    # HISTAMINA
    # ========================================================================
    "His": {
        "agent_name": "Histamina",
        "columns": {
        }
    },
}
