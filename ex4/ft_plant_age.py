# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plant_age.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: mhashimo <mhashimo@student.42tokyo.jp>     +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/05/08 19:44:26 by mhashimo          #+#    #+#              #
#    Updated: 2026/05/08 21:12:34 by mhashimo         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_plant_age():
    days = input("Enter plant age in days: ")
    if int(days) > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")

# ft_plant_age()
