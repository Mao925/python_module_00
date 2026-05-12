# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_water_reminder.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: mhashimo <mhashimo@student.42tokyo.jp>     +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/05/08 19:50:18 by mhashimo          #+#    #+#              #
#    Updated: 2026/05/08 21:12:39 by mhashimo         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_water_reminder():
    water = input("Days since last watering: ")
    if int(water) > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")

# ft_water_reminder()
