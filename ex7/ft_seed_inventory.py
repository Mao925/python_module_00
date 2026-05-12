# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_seed_inventory.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: mhashimo <mhashimo@student.42tokyo.jp>     +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/05/08 20:39:01 by mhashimo          #+#    #+#              #
#    Updated: 2026/05/08 21:17:36 by mhashimo         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "packets":
        param = "packets available"
    elif unit == "grams":
        param = "grams total"
    elif unit == "area":
        param = "square meters"
        print(f"{seed_type.capitalize()} seeds: covers {quantity}", param)
        return
    else:
        print("Unknown unit type")
        return
    print(f"{seed_type.capitalize()} seeds: {quantity}", param)

# ft_seed_inventory("tomato", 15, "packets")
# ft_seed_inventory("carrot", 8, "grams")
# ft_seed_inventory("lettuce", 12, "area")
