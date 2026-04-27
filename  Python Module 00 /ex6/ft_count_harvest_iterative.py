# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_count_harvest_iterative.py                       :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/24 14:20:24 by berkceli           #+#    #+#             #
#   Updated: 2026/04/24 14:28:07 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def ft_count_harvest_iterative():
    day = int(input("Days until harvest: "))
    for i in range(1, day + 1):
        print(f"Day {i}")
    print("Harvest time!")
