# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_recursive.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: mhashimo <mhashimo@student.42tokyo.jp>     +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/05/08 19:57:17 by mhashimo          #+#    #+#              #
#    Updated: 2026/05/08 21:13:17 by mhashimo         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def recursive_helper(num):
    if num == 1:
        print("Day", num)
    else:
        recursive_helper(num - 1)
        print("Day", num)


def ft_count_harvest_recursive():
    days = input("Days until harvest: ")
    recursive_helper(int(days))
    print("Harvest time!")

# ft_count_harvest_recursive()
