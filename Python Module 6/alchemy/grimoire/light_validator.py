# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   light_validator.py                                  :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli@student.42istanbul.com.tr          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/12/23 21:30:00 by berkceli           #+#    #+#             #
#   Updated: 2026/12/23 21:30:00 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed = light_spell_allowed_ingredients()
    lower_ingredients = ingredients.lower()
    if any(item in lower_ingredients for item in allowed):
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
