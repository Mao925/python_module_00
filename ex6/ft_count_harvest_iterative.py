# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_iterative.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: mhashimo <mhashimo@student.42tokyo.jp>     +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/05/08 19:53:45 by mhashimo          #+#    #+#              #
#    Updated: 2026/05/08 21:13:11 by mhashimo         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_iterative():
    days = input("Days until harvest: ")
    for i in range(int(days)):
        print("Day", i + 1)
    print("Harvest time!")

# ft_count_harvest_iterative()
